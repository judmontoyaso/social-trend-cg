import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Social Trends AI Content Generator",
  description: "Genera contenido basado en tendencias para redes sociales",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="es">
      <body className="antialiased">
        {children}
      </body>
    </html>
  );
}
