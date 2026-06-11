"use client";

import { createContext, useCallback, useContext, useEffect, useRef, useState } from "react";
import type { Prediction } from "@/types";

const WS_URL = process.env.NEXT_PUBLIC_WS_URL ?? "ws://localhost:8000/ws/predict";

interface WebSocketContextValue {
  isConnected: boolean;
  lastPrediction: Prediction | null;
  sendPrediction: (imageData: string) => void;
}

const WebSocketContext = createContext<WebSocketContextValue | null>(null);

export function WebSocketProvider({ children }: { children: React.ReactNode }) {
  const wsRef = useRef<WebSocket | null>(null);
  const [isConnected, setIsConnected] = useState(false);
  const [lastPrediction, setLastPrediction] = useState<Prediction | null>(null);

  useEffect(() => {
    const ws = new WebSocket(WS_URL);
    wsRef.current = ws;

    ws.onopen = () => setIsConnected(true);
    ws.onclose = () => setIsConnected(false);
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === "prediction") {
        setLastPrediction(data as Prediction);
      }
    };

    return () => ws.close();
  }, []);

  const sendPrediction = useCallback((imageData: string) => {
    if (wsRef.current?.readyState === WebSocket.OPEN) {
      wsRef.current.send(JSON.stringify({ type: "stroke", image: imageData }));
    }
  }, []);

  return (
    <WebSocketContext.Provider value={{ isConnected, lastPrediction, sendPrediction }}>
      {children}
    </WebSocketContext.Provider>
  );
}

export function useWebSocket() {
  const ctx = useContext(WebSocketContext);
  if (!ctx) throw new Error("useWebSocket must be used within WebSocketProvider");
  return ctx;
}
