export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function POST(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${DP}/api/v1/process-correction`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
