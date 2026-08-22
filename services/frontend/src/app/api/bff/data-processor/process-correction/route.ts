export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";
import { resolveDPBatchId } from "@/lib/bff-sync";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function POST(req: NextRequest) {
  const { supplier_batch_id: fmBatchId, version_id } = await req.json();
  try {
    const dpBatchId = await resolveDPBatchId(Number(fmBatchId));
    const r = await fetch(`${DP}/api/v1/process-correction`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ supplier_batch_id: dpBatchId, version_id }),
    });
    return NextResponse.json(await r.json(), { status: r.status });
  } catch (err: unknown) {
    return NextResponse.json({ detail: (err as Error).message }, { status: 404 });
  }
}
