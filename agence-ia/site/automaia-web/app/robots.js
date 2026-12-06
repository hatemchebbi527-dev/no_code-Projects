// Next.js App Router auto-generates /robots.txt from this file.
import { SITE_URL } from "@/lib/brand";

export default function robots() {
  return {
    rules: { userAgent: "*", allow: "/" },
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
