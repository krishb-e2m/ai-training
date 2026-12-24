import "./globals.css";

export const metadata = {
  title: "Hello World Full-Stack App",
  description: "Minimal Next.js, Flask, and PostgreSQL example",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
