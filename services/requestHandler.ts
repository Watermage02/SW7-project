import * as dbApiClient from "../clients/dbApiClient";
import * as router from "../router";
import type { Id, NewAlert } from "../types";
import * as forecasting from "./forecasting";

export class Forbidden extends Error {}
export class NotFound extends Error {}

async function ensureAccess(userId: Id, classroomId: Id): Promise<void> {
  // UserClassroom table: does this user belong to this classroom?
  if (!(await dbApiClient.userHasClassroom(userId, classroomId))) throw new Forbidden();
}

async function requireAdmin(userId: Id): Promise<void> {
  const user = await dbApiClient.getUserById(userId);
  if (!user || user.role !== "admin") throw new Forbidden();
}

function found<T>(result: T | null | undefined): T {
  if (result == null) throw new NotFound();
  return result;
}

// ---- Path 1: data and forecasts -> Router ----

export async function getReadings(userId: Id, classroomId: Id, start: Date, end: Date) {
  await ensureAccess(userId, classroomId);
  return router.getReadings(classroomId, start, end);
}

export async function requestForecast(userId: Id, classroomId: Id, horizonMinutes: number) {
  await ensureAccess(userId, classroomId);
  // forecasting calls router.getReadings itself
  return forecasting.forecast(classroomId, horizonMinutes);
}

// ---- Path 2: changes -> Database API directly ----

export async function updateAlertThreshold(userId: Id, classroomId: Id, thresholdPpm: number) {
  await ensureAccess(userId, classroomId);
  return dbApiClient.updateAlertThreshold(classroomId, thresholdPpm);
}

export async function saveAlert(alert: NewAlert) {
  // called by the alerts module, not by users (the "alert writes" arrow)
  return dbApiClient.createAlert(alert);
}

// ---- Classrooms ----
export async function listMyClassrooms(userId: Id) {
  return dbApiClient.listUserClassrooms(userId);
}

export async function createClassroom(userId: Id, fields: Record<string, unknown>) {
  await requireAdmin(userId);
  return dbApiClient.createClassroom(fields);
}

export async function updateClassroom(userId: Id, classroomId: Id, fields: Record<string, unknown>) {
  await requireAdmin(userId);
  return found(await dbApiClient.updateClassroom(classroomId, fields));
}

export async function deleteClassroom(userId: Id, classroomId: Id): Promise<void> {
  await requireAdmin(userId);
  found(await dbApiClient.deleteClassroom(classroomId));
}

// ---- Devices ----
export async function listDevices(userId: Id, classroomId?: Id | null) {
  if (classroomId != null) {
    await ensureAccess(userId, classroomId);
  } else {
    await requireAdmin(userId); // listing every device is an admin view
  }
  return dbApiClient.listDevices(classroomId ?? null);
}

export async function createDevice(userId: Id, fields: Record<string, unknown>) {
  await requireAdmin(userId);
  return dbApiClient.createDevice(fields);
}

export async function updateDevice(userId: Id, deviceId: Id, fields: Record<string, unknown>) {
  await requireAdmin(userId);
  return found(await dbApiClient.updateDevice(deviceId, fields));
}

export async function deleteDevice(userId: Id, deviceId: Id): Promise<void> {
  await requireAdmin(userId);
  found(await dbApiClient.deleteDevice(deviceId));
}

// ---- Subscriptions (always for the calling user) ----
export async function listMySubscriptions(userId: Id) {
  return dbApiClient.listSubscriptions(userId);
}

export async function subscribeToDevice(userId: Id, deviceId: Id) {
  return dbApiClient.createSubscription(userId, deviceId);
}

export async function unsubscribeFromDevice(userId: Id, deviceId: Id): Promise<void> {
  found(await dbApiClient.deleteSubscription(userId, deviceId));
}
