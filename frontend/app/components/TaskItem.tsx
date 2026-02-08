"use client";

import { useState } from "react";
import type { Task } from "@/app/types/task";

interface TaskItemProps {
  task: Task;
  onToggle: (taskId: number) => Promise<void>;
  onUpdate: (taskId: number, title: string, description: string | null) => Promise<void>;
  onDelete: (taskId: number) => Promise<void>;
}

export default function TaskItem({ task, onToggle, onUpdate, onDelete }: TaskItemProps) {
  const [editing, setEditing] = useState(false);
  const [title, setTitle] = useState(task.title);
  const [description, setDescription] = useState(task.description || "");
  const [loading, setLoading] = useState(false);

  async function handleToggle() {
    setLoading(true);
    try {
      await onToggle(task.id);
    } finally {
      setLoading(false);
    }
  }

  async function handleSave() {
    if (!title.trim()) return;
    setLoading(true);
    try {
      await onUpdate(task.id, title.trim(), description.trim() || null);
      setEditing(false);
    } finally {
      setLoading(false);
    }
  }

  async function handleDelete() {
    if (!confirm("Delete this task?")) return;
    setLoading(true);
    try {
      await onDelete(task.id);
    } finally {
      setLoading(false);
    }
  }

  if (editing) {
    return (
      <div className="flex gap-2 items-start p-3 bg-gray-50 rounded-md">
        <div className="flex-1 space-y-2">
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="block w-full px-2 py-1 border border-gray-300 rounded text-sm"
          />
          <input
            type="text"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Description"
            className="block w-full px-2 py-1 border border-gray-300 rounded text-sm"
          />
        </div>
        <button
          onClick={handleSave}
          disabled={loading || !title.trim()}
          className="px-3 py-1 bg-green-600 text-white rounded text-sm hover:bg-green-700 disabled:opacity-50"
        >
          Save
        </button>
        <button
          onClick={() => {
            setTitle(task.title);
            setDescription(task.description || "");
            setEditing(false);
          }}
          className="px-3 py-1 bg-gray-300 text-gray-700 rounded text-sm hover:bg-gray-400"
        >
          Cancel
        </button>
      </div>
    );
  }

  return (
    <div className="flex items-center gap-3 p-3 bg-white rounded-md border border-gray-200">
      <button
        onClick={handleToggle}
        disabled={loading}
        className={`w-5 h-5 rounded border-2 flex items-center justify-center flex-shrink-0 ${
          task.completed
            ? "bg-blue-600 border-blue-600 text-white"
            : "border-gray-300 hover:border-blue-400"
        }`}
        title={task.completed ? "Mark as pending" : "Mark as completed"}
      >
        {task.completed && (
          <svg className="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
          </svg>
        )}
      </button>

      <div className="flex-1 min-w-0">
        <p className={`text-sm font-medium ${task.completed ? "line-through text-gray-400" : "text-gray-900"}`}>
          {task.title}
        </p>
        {task.description && (
          <p className={`text-xs mt-0.5 ${task.completed ? "text-gray-300" : "text-gray-500"}`}>
            {task.description}
          </p>
        )}
      </div>

      <div className="flex gap-1 flex-shrink-0">
        <button
          onClick={() => setEditing(true)}
          className="px-2 py-1 text-xs text-gray-600 hover:bg-gray-100 rounded"
        >
          Edit
        </button>
        <button
          onClick={handleDelete}
          disabled={loading}
          className="px-2 py-1 text-xs text-red-600 hover:bg-red-50 rounded disabled:opacity-50"
        >
          Delete
        </button>
      </div>
    </div>
  );
}
