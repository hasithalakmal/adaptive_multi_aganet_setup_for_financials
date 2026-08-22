export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";
import { resolveDPBatchId } from "@/lib/bff-sync";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function GET(req: NextRequest, { params }: { params: { batchId: string; versionId: string } }) {
  const page = req.nextUrl.searchParams.get("page") ?? "1";
  const pageSize = req.nextUrl.searchParams.get("page_size") ?? "50";
  try {
    const dpBatchId = await resolveDPBatchId(Number(params.batchId));
    const r = await fetch(`${DP}/api/v1/quarantine-data/${dpBatchId}/${params.versionId}?page=${page}&page_size=${pageSize}`, { cache: "no-store" });
    return NextResponse.json(await r.json(), { status: r.status });
  } catch (err: unknown) {
    return NextResponse.json({ detail: (err as Error).message }, { status: 404 });
  }
}
