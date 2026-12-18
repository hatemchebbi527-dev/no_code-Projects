import { Montserrat, Inter } from "next/font/google";
import { notFound } from "next/navigation";
import { NextIntlClientProvider, hasLocale } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import "../globals.css";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import CodeBackground from "@/components/CodeBackground";
import { brand, SITE_URL } from "@/lib/brand";
import { routing } from "@/i18n/routing";
import { buildAlternates, ogLocale, localizedUrl } from "@/lib/seo";

const montserrat = Montserrat({
  subsets: ["latin"],
  weight: ["600", "700"],
  variable: "--font-montserrat",
  display: "swap",
});

const inter = Inter({
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  variable: "--font-inter",
  display: "swap",
});

// Code de suivi Metricool, copié depuis Metricool > Connexions > Web.
const METRICOOL_TRACKER =
  'function loadScript(a){var b=document.getElementsByTagName("head")[0],c=document.createElement("script");c.type="text/javascript",c.src="https://tracker.metricool.com/resources/be.js",c.onreadystatechange=a,c.onload=a,b.appendChild(c)}loadScript(function(){beTracker.t({hash:"32bca087a82818a2f35a004773fd963b"})});';

// Pré-génère toutes les langues au build.
export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}

export async function generateMetadata({ params }) {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "metadata.home" });

  return {
    metadataBase: new URL(SITE_URL),
    title: {
      default: t("title"),
      template: "%s | AutomaIA",
    },
    description: t("description"),
    alternates: buildAlternates("", locale),
    robots: { index: true, follow: true },
    openGraph: {
      type: "website",
      locale: ogLocale(locale),
      url: localizedUrl("", locale),
      siteName: "AutomaIA",
      title: t("ogTitle"),
      description: t("ogDescription"),
      images: [{ url: "/og-image.jpg", width: 1200, height: 630, alt: t("ogTitle") }],
    },
    twitter: {
      card: "summary_large_image",
      title: t("ogTitle"),
      description: t("ogDescription"),
      images: ["/og-image.jpg"],
    },
    icons: { icon: "/favicon.ico", apple: "/apple-touch-icon.png" },
  };
}

export default async function LocaleLayout({ children, params }) {
  const { locale } = await params;

  if (!hasLocale(routing.locales, locale)) {
    notFound();
  }

  // Active le rendu statique pour cette langue.
  setRequestLocale(locale);

  const t = await getTranslations({ locale, namespace: "brand" });

  // JSON-LD : entreprise locale (zone desservie, comme la fiche Google) + site.
  // Uniquement des faits vérifiés : pas de téléphone, pas d'adresse précise
  // (masquée sur la fiche Google), pas de note ni d'avis.
  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "ProfessionalService",
        "@id": `${SITE_URL}/#business`,
        name: brand.name,
        description: t("tagline"),
        url: localizedUrl("", locale),
        email: brand.email,
        logo: `${SITE_URL}/logo.png`,
        image: `${SITE_URL}/og-image.jpg`,
        address: {
          "@type": "PostalAddress",
          addressLocality: "Rimini",
          addressRegion: "Emilia-Romagna",
          addressCountry: "IT",
        },
        areaServed: ["Rimini", "Riccione", "Bellaria-Igea Marina", "Cattolica"].map(
          (name) => ({ "@type": "City", name })
        ),
        knowsAbout: [
          "Recensioni online",
          "Google Business Profile",
          "SEO locale",
          "Automazione dei processi",
        ],
        sameAs: brand.sameAs,
      },
      {
        "@type": "WebSite",
        "@id": `${SITE_URL}/#website`,
        name: brand.name,
        url: SITE_URL,
        inLanguage: locale,
        publisher: { "@id": `${SITE_URL}/#business` },
      },
    ],
  };

  return (
    <html lang={locale} className={`${montserrat.variable} ${inter.variable}`}>
      <head>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
        />
        {/* Suivi des visites Metricool (marque « Automa IA »), sans cookies.
            Code fourni par Metricool, laissé tel quel pour que leur bouton
            « Verify » le retrouve dans le HTML de chaque page. */}
        <script dangerouslySetInnerHTML={{ __html: METRICOOL_TRACKER }} />
      </head>
      <body>
        <NextIntlClientProvider>
          <CodeBackground />
          <Header />
          <main>{children}</main>
          <Footer />
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
