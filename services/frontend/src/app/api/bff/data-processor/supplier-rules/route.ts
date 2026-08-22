export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function GET(req: NextRequest) {
  const { searchParams } = new URL(req.url);
  const supplier_id = searchParams.get("supplier_id");
  const url = `${DP}/api/v1/supplier-rules${supplier_id ? `?supplier_id=${supplier_id}` : ""}`;
  const r = await fetch(url, { cache: "no-store" });
  return NextResponse.json(await r.json(), { status: r.status });
}

export async function POST(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${DP}/api/v1/supplier-rules`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
