export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const FM = process.env.FILE_MANAGER_URL ?? "http://localhost:8001";

export async function GET(req: NextRequest) {
  const supplierId = req.nextUrl.searchParams.get("supplier_id");
  const url = supplierId
    ? `${FM}/api/v1/supplier-batches?supplier_id=${supplierId}`
    : `${FM}/api/v1/supplier-batches`;
  const r = await fetch(url, { cache: "no-store" });
  return NextResponse.json(await r.json(), { status: r.status });
}

export async function POST(req: NextRequest) {
  const body = await req.json();
  const r = await fetch(`${FM}/api/v1/supplier-batches`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
