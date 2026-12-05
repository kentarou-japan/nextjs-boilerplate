import type { Metadata, Viewport } from "next";
import "./globals.css";
import RevealObserver from "./components/RevealObserver";

export const metadata: Metadata = {
  title: "フクロウ美容院 FUKURŌ ｜ 夜の森の、ちいさな美容室",
  description:
    "22時まで営業、2席だけの完全予約制。髪の苦労を持ち帰らせない「不苦労」の美容室。夜目のきくフクロウのように、あなたの髪の癖を見極めます。",
  openGraph: {
    title: "フクロウ美容院 FUKURŌ",
    description: "夜の森の、ちいさな美容室。22時まで営業・2席だけの完全予約制。",
    locale: "ja_JP",
    type: "website",
  },
};

export const viewport: Viewport = {
  themeColor: "#f4efe6",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="ja">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="" />
        {/* eslint-disable-next-line @next/next/no-page-custom-font */}
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Shippori+Mincho+B1:wght@400;600;800&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap"
        />
      </head>
      <body>
        {children}
        <RevealObserver />
      </body>
    </html>
  );
}
