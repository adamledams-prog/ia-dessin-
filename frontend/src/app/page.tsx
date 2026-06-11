import { GamePage } from "@/components/GamePage";
import { StatsBar } from "@/components/StatsBar";

export default function HomePage() {
  return (
    <main className="min-h-screen flex flex-col items-center p-6 gap-6">
      <header className="text-center">
        <h1 className="text-4xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
          DrawGuess AI
        </h1>
        <p className="text-text-muted mt-2">
          Dessine quelque chose — l&apos;IA devine, et apprend de tes corrections
        </p>
      </header>

      <StatsBar />
      <GamePage />
    </main>
  );
}
