import { auth } from "@/app/lib/auth";
import { SignJWT } from "jose";

/**
 * BFF Authentication Helper
 *
 * Server-side session validation and JWT generation for FastAPI backend.
 * JWTs are generated on-demand and never exposed to browser.
 */

/**
 * Get authenticated session and generate JWT for backend
 */
export async function getAuthenticatedSession(requestHeaders: Headers) {
  // Validate Better Auth session
  const session = await auth.api.getSession({
    headers: requestHeaders,
  });

  if (!session) {
    return { session: null, userId: null, token: null };
  }

  const userId = session.user.id;

  // Generate JWT compatible with FastAPI backend
  // Using same secret and algorithm (HS256) as backend expects
  const secret = new TextEncoder().encode(process.env.BETTER_AUTH_SECRET!);

  const token = await new SignJWT({ sub: userId })
    .setProtectedHeader({ alg: "HS256" })
    .setIssuedAt()
    .setExpirationTime("24h") // Match session lifetime
    .sign(secret);

  return { session, userId, token };
}

/**
 * Generate error responses for BFF routes
 */
export function createBFFError(message: string, status: number) {
  return {
    body: { detail: message },
    status,
  };
}
