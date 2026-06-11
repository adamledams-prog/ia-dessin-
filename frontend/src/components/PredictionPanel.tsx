"use client";

import { useState } from "react";
import { submitFeedback } from "@/lib/api";
import type { Prediction } from "@/types";

interface Props {
  prediction?: Prediction | null;
}

export function PredictionPanel({ prediction }: Props) {
  const [correction, setCorrection] = useState("");
  const [submitted, setSubmitted] = useState(false);

  if (!prediction) {
    return (
      <div className="flex-1 flex items-center justify-center rounded-xl bg-surface-light p-8">
        <p className="text-text-muted text-center">
          Dessine quelque chose pour voir la prédiction de l&apos;IA
        </p>
      </div>
    );
  }

  const handleSubmit = async () => {
    if (!correction.trim()) return;
    await submitFeedback({
      drawing_id: 0,
      corrected_label: correction.trim(),
      session_id: prediction.session_id,
    });
    setSubmitted(true);
  };

  return (
    <div className="flex-1 flex flex-col gap-4 rounded-xl bg-surface-light p-6">
      <h2 className="text-lg font-semibold">Prédiction</h2>

      <div className="text-center py-4">
        <p className="text-3xl font-bold text-primary">{prediction.label}</p>
        <p className="text-text-muted mt-1">
          Confiance : {Math.round(prediction.confidence * 100)}%
        </p>
      </div>

      {prediction.top_k && prediction.top_k.length > 1 && (
        <div className="space-y-2">
          <p className="text-sm text-text-muted">Autres possibilités :</p>
          {prediction.top_k.slice(1).map((p) => (
            <div key={p.label} className="flex justify-between text-sm">
              <span>{p.label}</span>
              <span className="text-text-muted">{Math.round(p.confidence * 100)}%</span>
            </div>
          ))}
        </div>
      )}

      <div className="mt-auto space-y-3">
        <p className="text-sm text-text-muted">
          L&apos;IA s&apos;est trompée ? Corrigez-la :
        </p>
        <input
          type="text"
          value={correction}
          onChange={(e) => setCorrection(e.target.value)}
          placeholder="Ex: chat, maison, arbre..."
          className="w-full px-3 py-2 rounded-lg bg-surface border border-surface-light text-text focus:outline-none focus:ring-2 focus:ring-primary"
        />
        <button
          onClick={handleSubmit}
          disabled={!correction.trim() || submitted}
          className="w-full py-2 rounded-lg bg-primary hover:bg-primary-dark disabled:opacity-50 transition font-medium"
        >
          {submitted ? "Merci ! L'IA apprend..." : "Corriger"}
        </button>
      </div>
    </div>
  );
}
