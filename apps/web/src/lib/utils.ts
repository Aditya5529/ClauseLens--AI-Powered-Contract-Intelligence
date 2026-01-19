import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"


export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function getApiUrl(path: string) {
  // Option A fallback: Direct to localhost:8000 if env var not set
  const baseUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
  // Ensure path starts with /
  const cleanPath = path.startsWith("/") ? path : `/${path}`;
  // If path already includes /api, don't double up if base also has it (though here base is root)
  return `${baseUrl}${cleanPath}`;
}
