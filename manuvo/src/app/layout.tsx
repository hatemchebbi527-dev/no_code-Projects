import type { Metadata, Viewport } from "next";
import { Geist, Geist_Mono, Bricolage_Grotesque } from "next/font/google";
import { NextIntlClientProvider } from "next-intl";
import { getLocale } from "next-intl/server";
import "./globals.css";
import { RTL_LOCALES, type Locale } from "@/lib/constants";
import { PWARegister } from "@/components/PWARegister";
import { InstallBanner } from "@/components/InstallBanner";
import { MetaPixel } from "@/components/MetaPixel";
import { UtmCapture } from "@/components/UtmCapture";
import { CookieBanner } from "@/components/CookieBanner";
import Script from "next/script";

// Suivi des visites Metricool (marque « Manuvo »), sans cookies.
// Code fourni par Metricool > Connexions > Web, laisse tel quel.
const METRICOOL_TRACKER =
  'function loadScript(a){var b=document.getElementsByTagName("head")[0],c=document.createElement("script");c.type="text/javascript",c.src="https://tracker.metricool.com/resources/be.js",c.onreadystatechange=a,c.onload=a,b.appendChild(c)}loadScript(function(){beTracker.t({hash:"c122b4942966c0eed402d29a892e8a08"})});';

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

// Font display (identita Manuvo) per i titoli.
const bricolage = Bricolage_Grotesque({
  variable: "--font-display",
  subsets: ["latin"],
  weight: ["600", "700", "800"],
});

export const metadata: Metadata = {
  title: "Manuvo",
  description: "Manuvo - il marketplace che collega artigiani e privati.",
  applicationName: "Manuvo",
  appleWebApp: {
    capable: true,
    statusBarStyle: "default",
    title: "Manuvo",
  },
  icons: {
    icon: "/icons/icon-192.png",
    apple: "/icons/apple-touch-icon.png",
  },
};

export const viewport: Viewport = {
  themeColor: "#FF5758",
};

export default async function RootLayout({ children }: LayoutProps<"/">) {
  const locale = await getLocale();
  const dir = RTL_LOCALES.includes(locale as Locale) ? "rtl" : "ltr";

  return (
    <html
      lang={locale}
      dir={dir}
      className={`${geistSans.variable} ${geistMono.variable} ${bricolage.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col">
        <NextIntlClientProvider>
          {children}
          <InstallBanner />
          <CookieBanner />
        </NextIntlClientProvider>
        <PWARegister />
        <MetaPixel />
        <UtmCapture />
        <Script
          id="metricool-tracker"
          dangerouslySetInnerHTML={{ __html: METRICOOL_TRACKER }}
        />
      </body>
    </html>
  );
}
