import * as dbApiClient from "../clients/dbApiClient";
import { settings } from "../config/settings";
import * as router from "../router";
import type { Id } from "../types";
import * as requestHandler from "./requestHandler";

/** Called by the timer. Never throws, so the scheduler keeps running. */
export async function checkAllClassrooms(): Promise<void> {
  let classrooms;
  try {
    classrooms = await dbApiClient.listClassroomsWithThresholds();
  } catch (err) {
    console.error("Could not load classrooms", err);
    return;
  }

  for (const c of classrooms) {
    try {
      await checkClassroom(c.id, c.threshold_ppm);
    } catch (err) {
      console.error(`Alert check failed for classroom ${c.id}`, err);
    }
  }
}

async function checkClassroom(classroomId: Id, thresholdPpm: number): Promise<void> {
  const now = new Date();
  const windowStart = new Date(now.getTime() - settings.ALERT_WINDOW_MINUTES * 60_000);

  const [readings] = await router.getReadings(classroomId, windowStart, now);
  if (readings.length < settings.ALERT_MIN_READINGS) return; // not enough data to decide

  const avg = readings.reduce((sum, r) => sum + r.co2_ppm, 0) / readings.length;
  const hasOpen = await dbApiClient.hasOpenAlert(classroomId);

  if (avg > thresholdPpm && !hasOpen) {
    await requestHandler.saveAlert({
      classroom_id: classroomId,
      co2_ppm: Math.round(avg),
      threshold_ppm: thresholdPpm,
      created_at: now.toISOString(),
    });
    console.info(`Alert created for classroom ${classroomId} (avg ${avg.toFixed(0)} ppm)`);
  } else if (avg <= thresholdPpm && hasOpen) {
    await dbApiClient.resolveAlert(classroomId);
    console.info(`Alert resolved for classroom ${classroomId} (avg ${avg.toFixed(0)} ppm)`);
  }
}
