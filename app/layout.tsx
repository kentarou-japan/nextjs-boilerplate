import type { Metadata, Viewport } from "next";
import { Bodoni_Moda, Shippori_Mincho, Zen_Kaku_Gothic_New } from "next/font/google";
import "./globals.css";

const display = Bodoni_Moda({
  variable: "--font-display",
  subsets: ["latin"],
  style: ["normal", "italic"],
});
const serif = Shippori_Mincho({
  variable: "--font-serif-ja",
  weight: ["500"],
  preload: false,
});
const sans = Zen_Kaku_Gothic_New({
  variable: "--font-sans-ja",
  weight: ["400", "700"],
  preload: false,
});

const title = "おやすみは、朝になってから。｜フクロウ専門ホテル 宵ノ木";
const description =
  "フクロウのための全7室のホテル。夕方に起き、夜に飛び、夜明けに眠る。体の大きさで選ぶ客室と、夜どおしのお世話をご案内します。";

export const metadata: Metadata = {
  title,
  description,
  openGraph: { title, description, type: "website", locale: "ja_JP" },
};

export const viewport: Viewport = { themeColor: "#17222f" };

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="ja" className={`${display.variable} ${serif.variable} ${sans.variable}`}>
      <body>{children}</body>
    </html>
  );
}
