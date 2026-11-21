import * as dbApiClient from "./clients/dbApiClient";
import * as deviceClient from "./clients/deviceClient";
import { DeviceError } from "./clients/deviceClient";
import type { Id, Reading } from "./types";

const BOUNDARY_MS = 60 * 60 * 1000; // 1 hour

/** Returns [readings, partial]. partial = true if the recent part couldn't be fetched. */
export async function getReadings(
  classroomId: Id,
  start: Date,
  end: Date,
): Promise<[Reading[], boolean]> {
  const boundary = new Date(Date.now() - BOUNDARY_MS);
  const readings: Reading[] = [];
  let partial = false;

  if (start < boundary) {
    // old part -> Database API
    const oldEnd = end < boundary ? end : boundary;
    readings.push(...(await dbApiClient.getReadings(classroomId, start, oldEnd)));
  }

  if (end > boundary) {
    // recent part -> the Pi
    const recentStart = start > boundary ? start : boundary;
    try {
      readings.push(...(await deviceClient.getReadings(classroomId, recentStart, end)));
    } catch (err) {
      if (!(err instanceof DeviceError)) throw err;
      partial = true;
    }
  }

  // ISO 8601 UTC strings sort correctly as plain strings
  readings.sort((a, b) => (a.timestamp < b.timestamp ? -1 : a.timestamp > b.timestamp ? 1 : 0));
  return [readings, partial];
}
