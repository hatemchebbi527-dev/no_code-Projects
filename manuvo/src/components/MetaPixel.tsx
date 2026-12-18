"use client";

// Manuvo - Meta Pixel : chargement unique + PageView a chaque navigation.
// Ne fait rien si NEXT_PUBLIC_META_PIXEL_ID n'est pas defini (dev / avant lancement)
// ni tant que le visiteur n'a pas accepte les cookies de marketing (CookieBanner).
import { useEffect } from "react";
import { usePathname } from "next/navigation";
import { META_PIXEL_ID, loadPixel } from "@/lib/pixel";
import { CONSENT_EVENT, getConsent } from "@/lib/consent";

export function MetaPixel() {
  const pathname = usePathname();

  // Le chargement est idempotent et vit dans lib/pixel : un evenement declenche
  // par un composant enfant (effet execute avant celui du layout) l'initialise aussi.
  // loadPixel ne charge rien sans consentement.
  useEffect(() => {
    loadPixel();
  }, []);

  // Acceptation dans le bandeau : on charge le Pixel et on compte la page en cours,
  // que la navigation n'a pas pu compter avant le consentement.
  useEffect(() => {
    if (!META_PIXEL_ID) return;
    function onConsent() {
      if (getConsent() !== "granted") return;
      loadPixel();
      window.fbq?.("track", "PageView");
    }
    window.addEventListener(CONSENT_EVENT, onConsent);
    return () => window.removeEventListener(CONSENT_EVENT, onConsent);
  }, []);

  // PageView a chaque changement de route (navigation SPA incluse).
  useEffect(() => {
    if (!META_PIXEL_ID || getConsent() !== "granted") return;
    loadPixel();
    window.fbq?.("track", "PageView");
  }, [pathname]);

  return null;
}
