import type { Request } from "express";
import rateLimit from "express-rate-limit";
import jwt from "jsonwebtoken";

import { settings } from "../config/settings";
import { decodeAccessToken } from "./auth";

const UNIT_MS = {
  second: 1_000,
  minute: 60_000,
  hour: 3_600_000,
  day: 86_400_000,
} as const;

/** Parses strings like "60 per minute" into express-rate-limit options. */
function parseLimit(spec: string): { limit: number; windowMs: number } {
  const m = /^\s*(\d+)\s+per\s+(second|minute|hour|day)\s*$/i.exec(spec);
  if (!m) throw new Error(`Invalid rate limit "${spec}" (expected e.g. "60 per minute")`);
  return { limit: Number(m[1]), windowMs: UNIT_MS[m[2].toLowerCase() as keyof typeof UNIT_MS] };
}

/** Per user if the request carries a valid token, otherwise per IP. */
export function rateLimitKey(req: Request): string {
  const header = req.headers.authorization ?? "";
  if (header.startsWith("Bearer ")) {
    try {
      const payload = decodeAccessToken(header.slice(7));
      return `user:${payload.sub}`;
    } catch (err) {
      if (!(err instanceof jwt.JsonWebTokenError)) throw err;
    }
  }
  // With express-rate-limit v8+, wrap this with its ipKeyGenerator helper (IPv6 handling).
  return `ip:${req.ip ?? "unknown"}`;
}

export function createLimiter(spec: string) {
  const { limit, windowMs } = parseLimit(spec);
  return rateLimit({
    windowMs,
    limit,
    keyGenerator: rateLimitKey,
    skip: (req) => req.method === "OPTIONS", // CORS preflight
    standardHeaders: true, // RateLimit-* headers
    legacyHeaders: true, // X-RateLimit-* headers (Retry-After is sent on 429)
    // default store is in memory; use a Redis store if you run several processes
  });
}

export const limiter = createLimiter(settings.RATE_LIMIT_DEFAULT);
