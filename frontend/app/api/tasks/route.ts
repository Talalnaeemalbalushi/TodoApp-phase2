import { NextRequest, NextResponse } from "next/server";
import { getAuthenticatedSession } from "@/app/lib/bff-auth";

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

/**
 * BFF Layer: GET /api/tasks
 *
 * - Reads Better Auth session server-side
 * - Generates JWT for FastAPI backend
 * - Forwards to FastAPI with Authorization header
 * - Never exposes JWT to browser
 */
export async function GET(request: NextRequest) {
  const { session, userId, token } = await getAuthenticatedSession(
    request.headers
  );

  if (!session || !userId || !token) {
    return NextResponse.json(
      { detail: "Authentication required" },
      { status: 401 }
    );
  }

  // Extract query params (status filter)
  const { searchParams } = new URL(request.url);
  const status = searchParams.get("status");
  const queryString = status && status !== "all" ? `?status=${status}` : "";

  try {
    // Forward request to FastAPI backend
    const response = await fetch(
      `${BACKEND_URL}/api/${userId}/tasks${queryString}`,
      {
        method: "GET",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        cache: "no-store",
      }
    );

    const data = await response.json();

    if (!response.ok) {
      return NextResponse.json(data, { status: response.status });
    }

    return NextResponse.json(data, { status: response.status });
  } catch (error) {
    console.error("BFF: Failed to fetch tasks:", error);
    return NextResponse.json(
      { detail: "Failed to fetch tasks from backend" },
      { status: 500 }
    );
  }
}

/**
 * BFF Layer: POST /api/tasks
 *
 * Creates a new task via FastAPI
 */
export async function POST(request: NextRequest) {
  const { session, userId, token } = await getAuthenticatedSession(
    request.headers
  );

  if (!session || !userId || !token) {
    return NextResponse.json(
      { detail: "Authentication required" },
      { status: 401 }
    );
  }

  try {
    const body = await request.json();

    const response = await fetch(`${BACKEND_URL}/api/${userId}/tasks`, {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
    });

    const data = await response.json();

    if (!response.ok) {
      return NextResponse.json(data, { status: response.status });
    }

    return NextResponse.json(data, { status: response.status });
  } catch (error) {
    console.error("BFF: Failed to create task:", error);
    return NextResponse.json(
      { detail: "Failed to create task" },
      { status: 500 }
    );
  }
}
