export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const MA = process.env.MULTI_AGENT_URL ?? "http://localhost:8005";

export async function POST(req: NextRequest) {
  const formData = await req.formData();
  const r = await fetch(`${MA}/api/v1/recommend`, {
    method: "POST",
    body: formData,
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
