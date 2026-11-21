import type { Id } from "../types";

// forecasting.py was empty, so this is only a typed placeholder.
// requestHandler.ts calls it; it should fetch data via router.getReadings itself.
export async function forecast(classroomId: Id, horizonMinutes: number): Promise<unknown> {
  throw new Error(`forecast(${classroomId}, ${horizonMinutes}) is not implemented yet`);
}
