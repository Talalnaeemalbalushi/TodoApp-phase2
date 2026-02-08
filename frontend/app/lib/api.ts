import type { Task, TaskCreate, TaskUpdate } from "@/app/types/task";

/**
 * BFF API Client
 *
 * Calls Next.js API routes (NOT FastAPI directly).
 * The BFF layer handles session extraction and JWT forwarding.
 * Browser never sees or handles JWT tokens.
 */

async function apiClient<T>(
  path: string,
  options: RequestInit = {}
): Promise<T> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...((options.headers as Record<string, string>) || {}),
  };

  const res = await fetch(path, {
    ...options,
    headers,
    credentials: "include", // Send cookies (Better Auth session)
    cache: "no-store",
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: "Request failed" }));
    throw new Error(error.detail || `HTTP ${res.status}`);
  }

  return res.json();
}

/**
 * List all tasks for the authenticated user
 * Calls: GET /api/tasks (BFF route)
 */
export function listTasks(status?: string): Promise<Task[]> {
  const query = status && status !== "all" ? `?status=${status}` : "";
  return apiClient<Task[]>(`/api/tasks${query}`);
}

/**
 * Create a new task
 * Calls: POST /api/tasks (BFF route)
 */
export function createTask(data: TaskCreate): Promise<Task> {
  return apiClient<Task>(`/api/tasks`, {
    method: "POST",
    body: JSON.stringify(data),
  });
}

/**
 * Get a single task by ID
 * Calls: GET /api/tasks/[id] (BFF route)
 */
export function getTask(taskId: number): Promise<Task> {
  return apiClient<Task>(`/api/tasks/${taskId}`);
}

/**
 * Update a task
 * Calls: PUT /api/tasks/[id] (BFF route)
 */
export function updateTask(taskId: number, data: TaskUpdate): Promise<Task> {
  return apiClient<Task>(`/api/tasks/${taskId}`, {
    method: "PUT",
    body: JSON.stringify(data),
  });
}

/**
 * Delete a task
 * Calls: DELETE /api/tasks/[id] (BFF route)
 */
export function deleteTask(taskId: number): Promise<{ detail: string }> {
  return apiClient<{ detail: string }>(`/api/tasks/${taskId}`, {
    method: "DELETE",
  });
}

/**
 * Toggle task completion status
 * Calls: PATCH /api/tasks/[id]/complete (BFF route)
 */
export function toggleComplete(taskId: number): Promise<Task> {
  return apiClient<Task>(`/api/tasks/${taskId}/complete`, {
    method: "PATCH",
  });
}
