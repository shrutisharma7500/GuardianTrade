import type { Metadata } from "next";
import { WalletProvider } from "./WalletProvider";
import './globals.css'; 



export const metadata: Metadata = {
  title: "GuardianTrade - AI Risk Manager",
  description: "AI-powered crypto risk management and portfolio protection",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>
        <WalletProvider>{children}</WalletProvider>
      </body>
    </html>
  );
}