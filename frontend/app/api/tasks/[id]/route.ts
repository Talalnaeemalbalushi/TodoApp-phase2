import { NextRequest, NextResponse } from "next/server";
import { getAuthenticatedSession } from "@/app/lib/bff-auth";

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

/**
 * BFF Layer: GET /api/tasks/[id]
 */
export async function GET(
  request: NextRequest,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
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
    const response = await fetch(
      `${BACKEND_URL}/api/${userId}/tasks/${id}`,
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

    return NextResponse.json(data);
  } catch (error) {
    console.error("BFF: Failed to fetch task:", error);
    return NextResponse.json(
      { detail: "Failed to fetch task" },
      { status: 500 }
    );
  }
}

/**
 * BFF Layer: PUT /api/tasks/[id]
 */
export async function PUT(
  request: NextRequest,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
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

    const response = await fetch(
      `${BACKEND_URL}/api/${userId}/tasks/${id}`,
      {
        method: "PUT",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify(body),
      }
    );

    const data = await response.json();

    if (!response.ok) {
      return NextResponse.json(data, { status: response.status });
    }

    return NextResponse.json(data);
  } catch (error) {
    console.error("BFF: Failed to update task:", error);
    return NextResponse.json(
      { detail: "Failed to update task" },
      { status: 500 }
    );
  }
}

/**
 * BFF Layer: DELETE /api/tasks/[id]
 */
export async function DELETE(
  request: NextRequest,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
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
    const response = await fetch(
      `${BACKEND_URL}/api/${userId}/tasks/${id}`,
      {
        method: "DELETE",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
      }
    );

    const data = await response.json();

    if (!response.ok) {
      return NextResponse.json(data, { status: response.status });
    }

    return NextResponse.json(data);
  } catch (error) {
    console.error("BFF: Failed to delete task:", error);
    return NextResponse.json(
      { detail: "Failed to delete task" },
      { status: 500 }
    );
  }
}
