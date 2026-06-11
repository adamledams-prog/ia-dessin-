const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export async function fetchStats() {
  const res = await fetch(`${API_URL}/api/v1/stats`);
  if (!res.ok) throw new Error("Failed to fetch stats");
  return res.json();
}

export async function fetchCategories() {
  const res = await fetch(`${API_URL}/api/v1/categories`);
  if (!res.ok) throw new Error("Failed to fetch categories");
  return res.json();
}

export async function submitFeedback(body: {
  drawing_id: number;
  corrected_label: string;
  session_id: string;
}) {
  const res = await fetch(`${API_URL}/api/v1/feedback`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error("Failed to submit feedback");
  return res.json();
}
