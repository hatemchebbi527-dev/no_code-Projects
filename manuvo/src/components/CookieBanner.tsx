"use client";

// Manuvo - bandeau de consentement aux cookies de marketing (Meta Pixel).
// Lignes directrices du Garante (10 juin 2021) : rien n'est charge avant le choix,
// « Accetta » et « Rifiuta » ont le meme poids, la X ferme en refusant, lien vers
// la Cookie policy. Le choix vaut 6 mois (lib/consent) et se modifie depuis la
// Cookie policy (CookiePreferencesButton).
import { useEffect, useState } from "react";
import Link from "next/link";
import { useTranslations } from "next-intl";
import { META_PIXEL_ID } from "@/lib/pixel";
import { CONSENT_EVENT, getConsent, setConsent } from "@/lib/consent";

// Vrai tant que le visiteur n'a pas repondu au bandeau. Calcule cote client
// seulement (le choix est dans le localStorage) : faux au premier rendu.
// Aussi utilise par InstallBanner, qui attend que le bandeau soit ferme.
export function useCookieBannerOpen(): boolean {
  const [open, setOpen] = useState(false);

  useEffect(() => {
    // Sans Pixel configure, le site n'utilise que des cookies techniques : pas de bandeau.
    if (!META_PIXEL_ID) return;
    const sync = () => setOpen(getConsent() === null);
    sync();
    window.addEventListener(CONSENT_EVENT, sync);
    return () => window.removeEventListener(CONSENT_EVENT, sync);
  }, []);

  return open;
}

export function CookieBanner() {
  const t = useTranslations("cookieBanner");
  const open = useCookieBannerOpen();

  if (!open) return null;

  const button =
    "flex-1 rounded-lg bg-red-700 px-4 py-2 text-sm font-semibold text-white transition hover:bg-red-800 sm:flex-none";

  return (
    <section
      aria-label={t("label")}
      className="fixed inset-x-0 bottom-0 z-[60] px-3 pb-[calc(env(safe-area-inset-bottom)+12px)] pt-2"
    >
      <div className="relative mx-auto max-w-xl rounded-2xl border border-neutral-200 bg-white p-4 shadow-lg">
        <p className="pe-7 text-sm leading-relaxed text-neutral-700">
          {t("text")}{" "}
          <Link href="/legal/cookie" className="font-medium text-red-700 underline">
            {t("policy")}
          </Link>
        </p>
        <div className="mt-3 flex gap-2">
          <button type="button" onClick={() => setConsent("denied")} className={button}>
            {t("reject")}
          </button>
          <button type="button" onClick={() => setConsent("granted")} className={button}>
            {t("accept")}
          </button>
        </div>
        <button
          type="button"
          onClick={() => setConsent("denied")}
          aria-label={t("close")}
          title={t("close")}
          className="absolute end-2 top-2 rounded-md p-1.5 text-neutral-400 hover:bg-neutral-100 hover:text-neutral-700"
        >
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
            <path d="M18 6 6 18M6 6l12 12" />
          </svg>
        </button>
      </div>
    </section>
  );
}
