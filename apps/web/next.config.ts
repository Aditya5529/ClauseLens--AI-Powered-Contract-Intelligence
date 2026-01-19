import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: process.env.NODE_ENV === 'production'
          ? 'http://api:8000/api/:path*' // Docker/Prod internal
          : 'http://localhost:8000/api/:path*', // Local Dev fallback
      },
    ]
  },
};

export default nextConfig;
