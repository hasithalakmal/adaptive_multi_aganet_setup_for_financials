export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function PUT(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${DP}/api/v1/publish/${body.supplier_batch_id}`, {
    method: "PUT",
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
