import crypto from "node:crypto";
import jwt from "jsonwebtoken";

import { settings } from "../config/settings";
import type { Id } from "../types";

export function verifyPassword(plain: string, hashedPassword: string): boolean {
  const plainHash = crypto.createHash("sha256").update(plain, "utf8").digest("hex");
  const a = Buffer.from(plainHash);
  const b = Buffer.from(hashedPassword);
  // timingSafeEqual throws if the lengths differ, so check first
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

export function createAccessToken(userId: Id): string {
  return jwt.sign({ sub: String(userId) }, settings.JWT_SECRET, {
    algorithm: settings.JWT_ALGORITHM,
    expiresIn: settings.JWT_EXPIRE_MINUTES * 60, // seconds
  });
}

export interface AccessTokenPayload extends jwt.JwtPayload {
  sub: string;
}

/** Returns the payload, or throws jwt.JsonWebTokenError (expired, bad signature...). */
export function decodeAccessToken(token: string): AccessTokenPayload {
  const payload = jwt.verify(token, settings.JWT_SECRET, {
    algorithms: [settings.JWT_ALGORITHM],
  });
  if (typeof payload === "string" || typeof payload.sub !== "string") {
    throw new jwt.JsonWebTokenError("invalid token payload");
  }
  return payload as AccessTokenPayload;
}
