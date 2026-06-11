"use client";

import { useEffect, useState } from "react";
import { fetchStats } from "@/lib/api";
import type { Stats } from "@/types";

export function StatsBar() {
  const [stats, setStats] = useState<Stats | null>(null);

  useEffect(() => {
    fetchStats().then(setStats).catch(() => {});
    const interval = setInterval(() => {
      fetchStats().then(setStats).catch(() => {});
    }, 30_000);
    return () => clearInterval(interval);
  }, []);

  if (!stats) return null;

  const items = [
    { label: "Dessins", value: stats.total_drawings },
    { label: "Catégories", value: stats.total_categories },
    { label: "Corrections", value: stats.corrected_drawings },
    { label: "Apprentissage", value: `${stats.learning_progress}%` },
  ];

  return (
    <div className="flex gap-6 flex-wrap justify-center">
      {items.map((item) => (
        <div key={item.label} className="text-center">
          <p className="text-2xl font-bold text-primary">{item.value}</p>
          <p className="text-xs text-text-muted">{item.label}</p>
        </div>
      ))}
    </div>
  );
}
