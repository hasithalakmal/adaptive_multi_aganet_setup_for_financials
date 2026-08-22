export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const FM = process.env.FILE_MANAGER_URL ?? "http://localhost:8001";

export async function GET(req: NextRequest) {
  const batchId = req.nextUrl.searchParams.get("supplier_batch_id");
  const qs = batchId ? `?supplier_batch_id=${batchId}` : "";
  const r = await fetch(`${FM}/api/v1/supplier-batch-inputs${qs}`, { cache: "no-store" });
  return NextResponse.json(await r.json(), { status: r.status });
}
