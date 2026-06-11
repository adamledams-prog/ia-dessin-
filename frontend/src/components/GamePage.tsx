"use client";

import { DrawingBoard } from "@/components/DrawingBoard";
import { PredictionPanel } from "@/components/PredictionPanel";
import { WebSocketProvider, useWebSocket } from "@/hooks/useWebSocket";

function GameContent() {
  const { lastPrediction } = useWebSocket();

  return (
    <div className="flex flex-col lg:flex-row gap-6 w-full max-w-5xl">
      <DrawingBoard />
      <PredictionPanel prediction={lastPrediction} />
    </div>
  );
}

export function GamePage() {
  return (
    <WebSocketProvider>
      <GameContent />
    </WebSocketProvider>
  );
}
