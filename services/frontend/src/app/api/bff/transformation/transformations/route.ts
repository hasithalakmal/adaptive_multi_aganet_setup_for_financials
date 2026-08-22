export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const TS = process.env.TRANSFORMATION_SERVICE_URL ?? "http://localhost:8003";

export async function GET() {
  const r = await fetch(`${TS}/api/v1/transformations`);
  return NextResponse.json(await r.json(), { status: r.status });
}

export async function POST(req: NextRequest) {
  const formData = await req.formData();
  const r = await fetch(`${TS}/api/v1/transformations`, { method: "POST", body: formData });
  return NextResponse.json(await r.json(), { status: r.status });
}
