// Manuvo - consentement aux cookies de marketing (Meta Pixel), cote client.
// Le choix est garde dans le navigateur (localStorage) : c'est une preference
// technique, qui ne demande pas de consentement. Il expire apres 6 mois, comme le
// prevoient les lignes directrices du Garante (10 juin 2021) avant de reposer la
// question a quelqu'un qui a refuse.

export type ConsentValue = "granted" | "denied";

const STORAGE_KEY = "manuvo_cookie_consent";
const MAX_AGE_MS = 180 * 24 * 60 * 60 * 1000; // 6 mois

// Evenement emis a chaque changement de choix (acceptation, refus ou remise a zero).
export const CONSENT_EVENT = "manuvo:consent";

type Stored = { value: ConsentValue; at: number };

// Choix en cours de validite, ou null si le visiteur n'a pas encore repondu
// (ou si son choix a plus de 6 mois).
export function getConsent(): ConsentValue | null {
  if (typeof window === "undefined") return null;
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as Partial<Stored>;
    if (parsed.value !== "granted" && parsed.value !== "denied") return null;
    if (typeof parsed.at !== "number" || Date.now() - parsed.at > MAX_AGE_MS) return null;
    return parsed.value;
  } catch {
    return null;
  }
}

export function setConsent(value: ConsentValue): void {
  if (typeof window === "undefined") return;
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ value, at: Date.now() } satisfies Stored));
  } catch {
    /* stockage indisponible (navigation privee stricte) : le choix vaut pour la page */
  }
  if (value === "denied") clearMetaCookies();
  window.dispatchEvent(new Event(CONSENT_EVENT));
}

// Efface le choix : le bandeau s'affiche de nouveau (bouton de la Cookie policy).
export function resetConsent(): void {
  if (typeof window === "undefined") return;
  try {
    localStorage.removeItem(STORAGE_KEY);
  } catch {
    /* rien a effacer */
  }
  clearMetaCookies();
  window.dispatchEvent(new Event(CONSENT_EVENT));
}

// Supprime les cookies poses par le Meta Pixel (_fbp, _fbc), sur l'hote courant
// et sur chacun de ses domaines parents (Meta les pose sur le domaine principal).
function clearMetaCookies(): void {
  const parts = window.location.hostname.split(".");
  const domains = [""];
  for (let i = 0; i < parts.length - 1; i++) domains.push("; domain=." + parts.slice(i).join("."));
  for (const name of ["_fbp", "_fbc"]) {
    for (const d of domains) document.cookie = `${name}=; Max-Age=0; path=/${d}`;
  }
}
