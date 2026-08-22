export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const FM = process.env.FILE_MANAGER_URL ?? "http://localhost:8001";

export async function GET(req: NextRequest) {
  const batchId = req.nextUrl.searchParams.get("supplier_batch_id");
  if (!batchId) return NextResponse.json([], { status: 200 });
  const r = await fetch(`${FM}/api/v1/supplier-batch-outputs?supplier_batch_id=${batchId}`);
  return NextResponse.json(await r.json(), { status: r.status });
}
