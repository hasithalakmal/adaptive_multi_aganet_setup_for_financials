export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const MA = process.env.MULTI_AGENT_URL ?? "http://localhost:8005";

export async function GET(_req: NextRequest, { params }: { params: { jobId: string } }) {
  const r = await fetch(`${MA}/api/v1/ingest/status/${params.jobId}`);
  return NextResponse.json(await r.json(), { status: r.status });
}
