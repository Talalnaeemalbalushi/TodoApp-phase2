"use client";

import { useEffect, useState, useCallback } from "react";
import { useRouter } from "next/navigation";
import { useSession, signOut } from "@/app/lib/auth-client";
import { listTasks, createTask, updateTask, deleteTask, toggleComplete } from "@/app/lib/api";
import type { Task } from "@/app/types/task";
import TaskForm from "@/app/components/TaskForm";
import TaskList from "@/app/components/TaskList";
import StatusFilter from "@/app/components/StatusFilter";

export default function DashboardPage() {
  const router = useRouter();
  const { data: session, isPending } = useSession();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [status, setStatus] = useState("all");
  const [error, setError] = useState("");
  const [loadingTasks, setLoadingTasks] = useState(true);

  const userId = session?.user?.id;
  const token = (session as unknown as { session?: { token?: string } })?.session?.token;

  const fetchTasks = useCallback(async () => {
    if (!userId || !token) return;
    setLoadingTasks(true);
    try {
      const data = await listTasks(userId, token, status);
      setTasks(data);
      setError("");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load tasks");
    } finally {
      setLoadingTasks(false);
    }
  }, [userId, token, status]);

  useEffect(() => {
    if (!isPending && !session) {
      router.push("/login");
    }
  }, [isPending, session, router]);

  useEffect(() => {
    if (userId && token) {
      fetchTasks();
    }
  }, [userId, token, fetchTasks]);

  async function handleCreate(title: string, description: string | null) {
    if (!userId || !token) return;
    try {
      await createTask(userId, token, { title, description });
      await fetchTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to create task");
    }
  }

  async function handleToggle(taskId: number) {
    if (!userId || !token) return;
    try {
      await toggleComplete(userId, token, taskId);
      await fetchTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to toggle task");
    }
  }

  async function handleUpdate(taskId: number, title: string, description: string | null) {
    if (!userId || !token) return;
    try {
      await updateTask(userId, token, taskId, { title, description });
      await fetchTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to update task");
    }
  }

  async function handleDelete(taskId: number) {
    if (!userId || !token) return;
    try {
      await deleteTask(userId, token, taskId);
      await fetchTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to delete task");
    }
  }

  async function handleSignOut() {
    await signOut();
    router.push("/login");
  }

  if (isPending) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-500">Loading...</p>
      </div>
    );
  }

  if (!session) return null;

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow-sm">
        <div className="max-w-3xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-xl font-bold text-gray-900">My Tasks</h1>
          <div className="flex items-center gap-4">
            <span className="text-sm text-gray-600">{session.user?.email}</span>
            <button
              onClick={handleSignOut}
              className="text-sm text-red-600 hover:text-red-700"
            >
              Sign out
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-3xl mx-auto px-4 py-8 space-y-6">
        {error && (
          <div className="bg-red-50 text-red-700 p-3 rounded text-sm">
            {error}
          </div>
        )}

        <TaskForm onSubmit={handleCreate} />

        <div className="flex items-center justify-between">
          <StatusFilter value={status} onChange={setStatus} />
          <span className="text-sm text-gray-500">{tasks.length} task(s)</span>
        </div>

        {loadingTasks ? (
          <p className="text-center text-gray-500 py-4">Loading tasks...</p>
        ) : (
          <TaskList
            tasks={tasks}
            onToggle={handleToggle}
            onUpdate={handleUpdate}
            onDelete={handleDelete}
          />
        )}
      </main>
    </div>
  );
}
