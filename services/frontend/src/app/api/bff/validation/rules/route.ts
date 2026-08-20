export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const VS = process.env.VALIDATION_SERVICE_URL ?? "http://localhost:8002";

export async function GET() {
  const r = await fetch(`${VS}/api/v1/rules`);
  return NextResponse.json(await r.json(), { status: r.status });
}

export async function POST(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${VS}/api/v1/rules`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
