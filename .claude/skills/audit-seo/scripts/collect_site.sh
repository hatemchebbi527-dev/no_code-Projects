#!/usr/bin/env bash
# Collecte le corpus d'un site pour l'audit (étape « Stage 0 » de claude-seo),
# avec curl à travers le proxy du conteneur : les scripts réseau du plugin
# échouent ici car ils exigent une résolution DNS locale.
#
# Usage : bash collect_site.sh <domaine-ou-url> <dossier-raw> [max-pages=50]
# Produit dans <dossier-raw> :
#   hosts.txt        réponses de l'apex et du www (qui redirige vers qui)
#   robots.txt, sitemap.xml, sitemap-urls.txt, llms-status.txt
#   redirects.tsv    URL du sitemap -> code HTTP -> cible de redirection
#   pages/index.tsv  nom de fichier -> URL réellement servie
#   pages/<nom>.html et pages/<nom>.headers
set -euo pipefail

INPUT="${1:?domaine ou URL requis}"
OUT="${2:?dossier de sortie requis}"
MAX="${3:-50}"
UA="Mozilla/5.0 (compatible; audit-seo)"
DOMAIN="$(echo "$INPUT" | sed -E 's#^https?://##; s#/.*$##; s#^www\.##')"
mkdir -p "$OUT/pages"
cd "$OUT"

fetch_code() { curl -sS -o /dev/null -A "$UA" -m 20 -w "%{http_code} %{redirect_url}" "$1" 2>/dev/null || echo "ERR"; }

# 1. Quel hôte sert réellement le site ?
{
  echo "https://$DOMAIN/ -> $(fetch_code "https://$DOMAIN/")"
  echo "https://www.$DOMAIN/ -> $(fetch_code "https://www.$DOMAIN/")"
} > hosts.txt
FINAL="$(curl -sSL -A "$UA" -m 20 -o /dev/null -w "%{url_effective}" "https://$DOMAIN/")"
BASE="$(echo "$FINAL" | sed -E 's#^(https?://[^/]+).*#\1#')"
echo "BASE=$BASE" >> hosts.txt
cat hosts.txt

# 2. robots.txt, sitemap(s), llms.txt
curl -sSL -A "$UA" -m 20 "$BASE/robots.txt" -o robots.txt || true
SITEMAP="$(grep -i '^sitemap:' robots.txt 2>/dev/null | head -1 | sed -E 's/^[Ss]itemap:[[:space:]]*//' | tr -d '\r')"
SITEMAP="${SITEMAP:-$BASE/sitemap.xml}"
curl -sSL -A "$UA" -m 20 "$SITEMAP" -o sitemap.xml || true
if grep -q "<sitemapindex" sitemap.xml 2>/dev/null; then
  # Index de sitemaps : on concatène les sitemaps enfants.
  for child in $(grep -oE "<loc>[^<]+</loc>" sitemap.xml | sed 's/<[^>]*>//g'); do
    curl -sSL -A "$UA" -m 20 "$child"
  done > sitemap-children.xml
  grep -oE "<loc>[^<]+</loc>" sitemap-children.xml | sed 's/<[^>]*>//g' > sitemap-urls.txt
else
  grep -oE "<loc>[^<]+</loc>" sitemap.xml 2>/dev/null | sed 's/<[^>]*>//g' > sitemap-urls.txt || true
fi
[[ -s sitemap-urls.txt ]] || echo "$BASE/" > sitemap-urls.txt
echo "llms.txt -> $(fetch_code "$BASE/llms.txt")" > llms-status.txt
echo "Sitemap: $SITEMAP ($(wc -l < sitemap-urls.txt) URL)"; cat llms-status.txt

# 3. Pages : statut de l'URL déclarée, puis la page servie (redirections suivies).
: > redirects.tsv; : > pages/index.tsv
head -n "$MAX" sitemap-urls.txt | while read -r url; do
  [[ -z "$url" ]] && continue
  printf "%s\t%s\n" "$url" "$(fetch_code "$url" | tr ' ' '\t')" >> redirects.tsv
  path="$(echo "$url" | sed -E 's#^https?://[^/]+##')"
  name="$(echo "${path:-/}" | sed -E 's#^/##; s#/$##; s#[^A-Za-z0-9._-]#_#g')"
  name="${name:-home}"
  served="$(curl -sSL -A "$UA" -m 30 -D "pages/$name.headers" -o "pages/$name.html" -w "%{url_effective}" "$url" || echo "ERR")"
  printf "%s\t%s\n" "$name" "$served" >> pages/index.tsv
done
echo "Pages téléchargées : $(wc -l < pages/index.tsv)"
