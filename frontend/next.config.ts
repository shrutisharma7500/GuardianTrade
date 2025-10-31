import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  experimental: {
    // cast to any to bypass TS error
    appDir: true as any,
  } as any,
};

export default nextConfig;
