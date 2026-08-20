export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const MA = process.env.MULTI_AGENT_URL ?? "http://localhost:8005";

export async function POST(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${MA}/api/v1/ingest`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
