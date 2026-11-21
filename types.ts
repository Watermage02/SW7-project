// Shared types. Fields are inferred from how the Python code uses them;
// extend them to match what the Database API really returns.

export type Id = string | number;

export interface Reading {
  co2_ppm: number;
  timestamp: string; // ISO 8601 UTC, sorted as a string by the router
  [key: string]: unknown;
}

export interface Classroom {
  id: Id;
  threshold_ppm: number;
}

export interface NewAlert {
  classroom_id: Id;
  co2_ppm: number;
  threshold_ppm: number;
  created_at: string; // ISO 8601
}

export interface User {
  id: Id;
  password_hash: string;
  role?: string;
}
