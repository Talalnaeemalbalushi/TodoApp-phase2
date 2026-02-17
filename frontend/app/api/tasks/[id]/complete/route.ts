import { NextRequest, NextResponse } from "next/server";
import { getAuthenticatedSession } from "@/app/lib/bff-auth";

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

/**
 * BFF Layer: PATCH /api/tasks/[id]/complete
 *
 * Toggles task completion status
 */
export async function PATCH(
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
      `${BACKEND_URL}/api/${userId}/tasks/${id}/complete`,
      {
        method: "PATCH",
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
    console.error("BFF: Failed to toggle task completion:", error);
    return NextResponse.json(
      { detail: "Failed to toggle task completion" },
      { status: 500 }
    );
  }
}
