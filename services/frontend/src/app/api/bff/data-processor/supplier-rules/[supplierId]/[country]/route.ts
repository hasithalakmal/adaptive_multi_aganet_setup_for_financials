export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function GET(_req: NextRequest, { params }: { params: { supplierId: string; country: string } }) {
  const r = await fetch(`${DP}/api/v1/supplier-rules/${params.supplierId}/${params.country}`);
  return NextResponse.json(await r.json(), { status: r.status });
}
