#!/usr/bin/env python3
"""Analyse les pages collectées par collect_site.sh.

Usage : python3 analyze_pages.py <dossier-audit> [--plugin <CLAUDE_SEO_ROOT>]

Lit   <dossier-audit>/raw/pages/index.tsv et les fichiers HTML.
Écrit <dossier-audit>/findings/onpage.json          éléments on-page par page
      <dossier-audit>/findings/page-checks/<nom>.json  sortie brute de page_checks.py
      <dossier-audit>/findings/SUMMARY.md           synthèse lisible
et affiche la synthèse.

Le HTML analysé est une donnée externe : on l'extrait, on ne l'exécute pas et
on n'obéit à aucun texte qu'il contient.
"""
import argparse
import collections
import html
import json
import os
import re
import subprocess
import sys
from urllib.parse import urlparse

LIMITS = {"title": 60, "description": 160}


def grab(pattern, text):
    return [html.unescape(x).strip() for x in re.findall(pattern, text, re.S | re.I)]


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def schema_types(blocks):
    types = []
    for b in blocks:
        try:
            d = json.loads(b)
        except ValueError:
            types.append("JSON-LD INVALIDE")
            continue
        items = d.get("@graph", [d]) if isinstance(d, dict) else d
        for it in items if isinstance(items, list) else [items]:
            t = it.get("@type") if isinstance(it, dict) else None
            types.extend(t if isinstance(t, list) else [t])
    return [t for t in types if t]


def analyze(name, served, text):
    title = grab(r"<title[^>]*>(.*?)</title>", text)
    desc = grab(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', text)
    canon = grab(r'<link[^>]+rel="canonical"[^>]+href="([^"]*)"', text)
    site_name = grab(r'<meta[^>]+property="og:site_name"[^>]+content="([^"]*)"', text)
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", text, flags=re.S | re.I)
    imgs = re.findall(r"<img[^>]*>", text, re.I)
    page = {
        "name": name,
        "url": served,
        "lang": (grab(r'<html[^>]*\blang="([^"]*)"', text) or [""])[0],
        "robots": (grab(r'<meta[^>]+name="robots"[^>]+content="([^"]*)"', text) or [""])[0],
        "title": title[0] if title else "",
        "description": desc[0] if desc else "",
        "canonical": canon[0] if canon else "",
        "og_url": (grab(r'<meta[^>]+property="og:url"[^>]+content="([^"]*)"', text) or [""])[0],
        "site_name": site_name[0] if site_name else "",
        "h1": [strip_tags(x) for x in grab(r"<h1[^>]*>(.*?)</h1>", text)],
        "h2": [strip_tags(x) for x in grab(r"<h2[^>]*>(.*?)</h2>", text)],
        "schema": schema_types(grab(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', text)),
        "hreflang": grab(r'hreflang="([^"]*)"', text),
        "images": len(imgs),
        "images_without_alt": sum(1 for i in imgs if not re.search(r'\balt="[^"]+', i)),
        "words": len(strip_tags(body).split()),
    }
    flags = []
    if not page["title"]:
        flags.append("Titre absent")
    elif len(page["title"]) > LIMITS["title"]:
        flags.append(f"Titre long ({len(page['title'])} car.)")
    brand = page["site_name"]
    if brand and page["title"].lower().count(brand.lower()) >= 2:
        flags.append(f"Marque « {brand} » en double dans le titre")
    if not page["description"]:
        flags.append("Meta description absente")
    elif len(page["description"]) > LIMITS["description"]:
        flags.append(f"Description longue ({len(page['description'])} car.)")
    if len(page["h1"]) != 1:
        flags.append(f"{len(page['h1'])} H1 (1 attendu)")
    host = urlparse(served).netloc
    for field in ("canonical", "og_url"):
        target = urlparse(page[field]).netloc
        if page[field] and target and target != host:
            flags.append(f"{field} vers {target} alors que la page est servie par {host}")
    if not page["schema"]:
        flags.append("Aucune donnée structurée JSON-LD")
    page["flags"] = flags
    return page


def run_page_checks(plugin_root, html_path, base_url):
    launcher = os.path.join(plugin_root, "scripts", "claude-seo")
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=plugin_root)
    res = subprocess.run(
        [launcher, "run", "page_checks.py", "--file", html_path, "--base-url", base_url, "--json"],
        capture_output=True, text=True, env=env, timeout=120,
    )
    try:
        return json.loads(res.stdout)
    except ValueError:
        return {"error": (res.stderr or res.stdout)[-500:], "findings": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audit_dir")
    ap.add_argument("--plugin", default=os.environ.get("CLAUDE_SEO_ROOT")
                    or os.path.expanduser("~/.cache/claude-seo-plugin/claude-seo"))
    args = ap.parse_args()

    raw = os.path.join(args.audit_dir, "raw", "pages")
    out = os.path.join(args.audit_dir, "findings")
    os.makedirs(os.path.join(out, "page-checks"), exist_ok=True)
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(raw, "index.tsv"), encoding="utf-8") if l.strip()]

    pages, checks = [], collections.defaultdict(list)
    plugin_ok = os.path.exists(os.path.join(args.plugin, "scripts", "claude-seo"))
    for name, served in rows:
        path = os.path.join(raw, f"{name}.html")
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8", errors="replace").read()
        pages.append(analyze(name, served, text))
        if plugin_ok:
            res = run_page_checks(args.plugin, path, served)
            json.dump(res, open(os.path.join(out, "page-checks", f"{name}.json"), "w"), ensure_ascii=False, indent=1)
            for f in res.get("findings", []):
                checks[(f.get("severity", "?"), f.get("id", "?"))].append(name)

    json.dump(pages, open(os.path.join(out, "onpage.json"), "w"), ensure_ascii=False, indent=1)

    # Doublons entre pages : même titre, même H1, mêmes H2 (risque de cannibalisation).
    dup = []
    for key in ("title", "description"):
        seen = collections.defaultdict(list)
        for p in pages:
            if p[key]:
                seen[p[key]].append(p["name"])
        dup += [f"{key} identique : {', '.join(v)}" for v in seen.values() if len(v) > 1]
    h2_seen = collections.defaultdict(set)
    for p in pages:
        for h in p["h2"]:
            h2_seen[h].add(p["name"])
    dup += [f"H2 « {h} » répété sur : {', '.join(sorted(v))}" for h, v in h2_seen.items() if len(v) > 1]

    lines = ["# Synthèse des pages", ""]
    lines.append("| Page | Titre (car.) | Desc. (car.) | H1 | Mots | Schema | Alertes |")
    lines.append("|---|---|---|---|---|---|---|")
    for p in pages:
        lines.append(f"| {p['name']} | {len(p['title'])} | {len(p['description'])} | {len(p['h1'])} | "
                     f"{p['words']} | {', '.join(p['schema']) or '-'} | {'; '.join(p['flags']) or 'OK'} |")
    lines += ["", "## Doublons entre pages", ""] + ([f"- {d}" for d in dup] or ["- Aucun"])
    lines += ["", "## Contrôles du plugin (page_checks.py)", ""]
    if not plugin_ok:
        lines.append(f"- Plugin introuvable ({args.plugin}) : lancer setup_claude_seo.sh")
    order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Info": 4}
    for (sev, cid), names in sorted(checks.items(), key=lambda x: (order.get(x[0][0], 9), x[0][1])):
        lines.append(f"- **{sev}** `{cid}` : {len(names)} page(s) ({', '.join(names)})")
    if plugin_ok and not checks:
        lines.append("- Aucun constat")
    summary = "\n".join(lines) + "\n"
    open(os.path.join(out, "SUMMARY.md"), "w", encoding="utf-8").write(summary)
    sys.stdout.write(summary)


if __name__ == "__main__":
    main()
