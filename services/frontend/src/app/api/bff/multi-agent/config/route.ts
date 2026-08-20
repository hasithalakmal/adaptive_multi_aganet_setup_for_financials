export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const MA = process.env.MULTI_AGENT_URL ?? "http://localhost:8005";

export async function GET() {
  const r = await fetch(`${MA}/api/v1/config`);
  return NextResponse.json(await r.json(), { status: r.status });
}

export async function PUT(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${MA}/api/v1/config`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
