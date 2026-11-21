import "dotenv/config";

function str(name: string, fallback: string): string {
  return process.env[name] ?? fallback;
}

function int(name: string, fallback: number): number {
  const raw = process.env[name];
  if (raw === undefined) return fallback;
  const n = Number.parseInt(raw, 10);
  if (Number.isNaN(n)) throw new Error(`Environment variable ${name} must be an integer`);
  return n;
}

function float(name: string, fallback: number): number {
  const raw = process.env[name];
  if (raw === undefined) return fallback;
  const n = Number.parseFloat(raw);
  if (Number.isNaN(n)) throw new Error(`Environment variable ${name} must be a number`);
  return n;
}

export const settings = {
  DB_API_URL: str("DB_API_URL", "http://localhost:8001"),
  DB_API_KEY: str("DB_API_KEY", ""),

  JWT_SECRET: str("JWT_SECRET", ""),
  JWT_ALGORITHM: "HS256" as const,
  JWT_EXPIRE_MINUTES: int("JWT_EXPIRE_MINUTES", 60),

  origins: str("ORIGINS", "http://localhost:3000")
    .split(",")
    .map((o) => o.trim()),

  RATE_LIMIT_DEFAULT: str("RATE_LIMIT_DEFAULT", "60 per minute"),
  RATE_LIMIT_LOGIN: str("RATE_LIMIT_LOGIN", "10 per minute"),

  USE_FAKE_DB_API: str("USE_FAKE_DB_API", "false").toLowerCase() === "true",

  DEVICE_API_KEY: str("DEVICE_API_KEY", ""),
  DEVICE_TIMEOUT_SECONDS: float("DEVICE_TIMEOUT_SECONDS", 3),

  ALERT_WINDOW_MINUTES: int("ALERT_WINDOW_MINUTES", 5),
  ALERT_MIN_READINGS: int("ALERT_MIN_READINGS", 6),
} as const;
