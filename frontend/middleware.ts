import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

export function middleware(req: NextRequest) {
  const { pathname } = req.nextUrl;

  // Protect dashboard routes
  const isProtected =
    pathname === "/dashboard" || pathname.startsWith("/dashboard/");

  if (!isProtected) return NextResponse.next();

  // Better Auth default session cookie name
  const hasSession = req.cookies.get("better-auth.session_token");

  if (!hasSession) {
    const url = req.nextUrl.clone();
    url.pathname = "/login";
    url.searchParams.set("next", pathname);
    return NextResponse.redirect(url);
  }

  return NextResponse.next();
}

export const config = {
  matcher: ["/dashboard/:path*"],
};
