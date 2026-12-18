"use client";

// Manuvo - bouton de la Cookie policy pour revenir sur son choix (retrait du
// consentement aussi simple que son octroi). Efface le choix, supprime les cookies
// Meta et recharge la page : le Pixel deja charge disparait et le bandeau revient.
import { useTranslations } from "next-intl";
import { META_PIXEL_ID } from "@/lib/pixel";
import { resetConsent } from "@/lib/consent";

export function CookiePreferencesButton() {
  const t = useTranslations("cookieBanner");
  if (!META_PIXEL_ID) return null;

  return (
    <button
      type="button"
      onClick={() => {
        resetConsent();
        window.location.reload();
      }}
      className="mt-8 rounded-lg bg-red-700 px-4 py-2 text-sm font-semibold text-white transition hover:bg-red-800"
    >
      {t("manage")}
    </button>
  );
}
