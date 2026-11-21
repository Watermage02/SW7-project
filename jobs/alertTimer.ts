import { checkAllClassrooms } from "./alerts";

const INTERVAL_MS = 60_000; // every minute

let timer: NodeJS.Timeout | null = null;
let running = false;

export function startAlertTimer(): void {
  if (timer !== null) return; // already running, don't start twice

  timer = setInterval(async () => {
    // Never run two checks at the same time; a missed tick is skipped, not queued
    // (this covers both max_instances=1 and coalesce=True from APScheduler).
    if (running) return;
    running = true;
    try {
      await checkAllClassrooms();
    } finally {
      running = false;
    }
  }, INTERVAL_MS);

  console.info("Alert timer started");
}

export function stopAlertTimer(): void {
  if (timer !== null) {
    clearInterval(timer);
    timer = null;
  }
}
