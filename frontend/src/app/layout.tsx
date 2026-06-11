import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "DrawGuess AI",
  description: "Dessine, l'IA devine — et apprend de tes corrections",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="fr">
      <body>{children}</body>
    </html>
  );
}
