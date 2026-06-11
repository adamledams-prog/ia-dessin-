"use client";

import { useCallback, useRef } from "react";
import { useWebSocket } from "@/hooks/useWebSocket";
import { cn } from "@/lib/utils";

const CANVAS_SIZE = 512;
const STROKE_COLOR = "#ffffff";
const STROKE_WIDTH = 4;

export function DrawingBoard() {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const isDrawing = useRef(false);
  const { isConnected, sendPrediction, lastPrediction } = useWebSocket();

  const getContext = () => canvasRef.current?.getContext("2d");

  const startDraw = useCallback((e: React.MouseEvent | React.TouchEvent) => {
    isDrawing.current = true;
    const ctx = getContext();
    if (!ctx) return;

    const point = getPoint(e);
    ctx.beginPath();
    ctx.moveTo(point.x, point.y);
  }, []);

  const draw = useCallback(
    (e: React.MouseEvent | React.TouchEvent) => {
      if (!isDrawing.current) return;
      const ctx = getContext();
      if (!ctx) return;

      const point = getPoint(e);
      ctx.lineWidth = STROKE_WIDTH;
      ctx.lineCap = "round";
      ctx.strokeStyle = STROKE_COLOR;
      ctx.lineTo(point.x, point.y);
      ctx.stroke();
    },
    []
  );

  const endDraw = useCallback(() => {
    if (!isDrawing.current) return;
    isDrawing.current = false;

    const canvas = canvasRef.current;
    if (!canvas) return;

    const imageData = canvas.toDataURL("image/png");
    sendPrediction(imageData);
  }, [sendPrediction]);

  const clearCanvas = useCallback(() => {
    const canvas = canvasRef.current;
    const ctx = getContext();
    if (!canvas || !ctx) return;

    ctx.fillStyle = "#000000";
    ctx.fillRect(0, 0, CANVAS_SIZE, CANVAS_SIZE);
  }, []);

  return (
    <div className="flex flex-col gap-3 flex-1">
      <div className="flex items-center justify-between">
        <h2 className="text-lg font-semibold">Canvas</h2>
        <div className="flex items-center gap-3">
          <span
            className={cn(
              "text-xs px-2 py-1 rounded-full",
              isConnected
                ? "bg-green-500/20 text-green-400"
                : "bg-red-500/20 text-red-400"
            )}
          >
            {isConnected ? "Connecté" : "Déconnecté"}
          </span>
          <button
            onClick={clearCanvas}
            className="px-3 py-1 text-sm rounded-lg bg-surface-light hover:bg-primary/20 transition"
          >
            Effacer
          </button>
        </div>
      </div>

      <canvas
        ref={canvasRef}
        width={CANVAS_SIZE}
        height={CANVAS_SIZE}
        className="rounded-xl border border-surface-light cursor-crosshair touch-none w-full aspect-square"
        onMouseDown={startDraw}
        onMouseMove={draw}
        onMouseUp={endDraw}
        onMouseLeave={endDraw}
        onTouchStart={startDraw}
        onTouchMove={draw}
        onTouchEnd={endDraw}
      />

      {lastPrediction && (
        <p className="text-sm text-text-muted text-center">
          Prédiction : <strong className="text-text">{lastPrediction.label}</strong>{" "}
          ({Math.round(lastPrediction.confidence * 100)}%)
        </p>
      )}
    </div>
  );
}

function getPoint(e: React.MouseEvent | React.TouchEvent) {
  const canvas = e.target as HTMLCanvasElement;
  const rect = canvas.getBoundingClientRect();
  const scaleX = canvas.width / rect.width;
  const scaleY = canvas.height / rect.height;

  if ("touches" in e) {
    return {
      x: (e.touches[0].clientX - rect.left) * scaleX,
      y: (e.touches[0].clientY - rect.top) * scaleY,
    };
  }
  return {
    x: (e.clientX - rect.left) * scaleX,
    y: (e.clientY - rect.top) * scaleY,
  };
}
