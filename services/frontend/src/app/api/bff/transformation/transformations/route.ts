export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const TS = process.env.TRANSFORMATION_SERVICE_URL ?? "http://localhost:8003";

export async function GET() {
  const r = await fetch(`${TS}/api/v1/transformations`);
  return NextResponse.json(await r.json(), { status: r.status });
}

export async function POST(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${TS}/api/v1/transformations`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
