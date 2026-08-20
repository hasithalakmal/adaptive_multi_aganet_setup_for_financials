export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function GET(req: NextRequest, { params }: { params: { batchId: string; versionId: string } }) {
  const page = req.nextUrl.searchParams.get("page") ?? "1";
  const r = await fetch(`${DP}/api/v1/quarantine-data/${params.batchId}/${params.versionId}?page=${page}`);
  return NextResponse.json(await r.json(), { status: r.status });
}
