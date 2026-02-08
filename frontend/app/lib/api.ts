import type { Task, TaskCreate, TaskUpdate } from "@/app/types/task";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

async function apiClient<T>(
  path: string,
  options: RequestInit = {}
): Promise<T> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...((options.headers as Record<string, string>) || {}),
  };

  const res = await fetch(`${API_URL}${path}`, {
    ...options,
    headers,
    credentials: "include",
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: "Request failed" }));
    throw new Error(error.detail || `HTTP ${res.status}`);
  }

  return res.json();
}

export function listTasks(
  userId: string,
  token: string,
  status?: string
): Promise<Task[]> {
  const query = status && status !== "all" ? `?status=${status}` : "";
  return apiClient<Task[]>(`/api/${userId}/tasks${query}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
}

export function createTask(
  userId: string,
  token: string,
  data: TaskCreate
): Promise<Task> {
  return apiClient<Task>(`/api/${userId}/tasks`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` },
    body: JSON.stringify(data),
  });
}

export function getTask(
  userId: string,
  token: string,
  taskId: number
): Promise<Task> {
  return apiClient<Task>(`/api/${userId}/tasks/${taskId}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
}

export function updateTask(
  userId: string,
  token: string,
  taskId: number,
  data: TaskUpdate
): Promise<Task> {
  return apiClient<Task>(`/api/${userId}/tasks/${taskId}`, {
    method: "PUT",
    headers: { Authorization: `Bearer ${token}` },
    body: JSON.stringify(data),
  });
}

export function deleteTask(
  userId: string,
  token: string,
  taskId: number
): Promise<{ detail: string }> {
  return apiClient<{ detail: string }>(`/api/${userId}/tasks/${taskId}`, {
    method: "DELETE",
    headers: { Authorization: `Bearer ${token}` },
  });
}

export function toggleComplete(
  userId: string,
  token: string,
  taskId: number
): Promise<Task> {
  return apiClient<Task>(`/api/${userId}/tasks/${taskId}/complete`, {
    method: "PATCH",
    headers: { Authorization: `Bearer ${token}` },
  });
}
