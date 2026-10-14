export const dynamic = "force-dynamic";
import { NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function GET() {
  try {
    const r = await fetch(`${DP}/api/v1/dashboard/supplier-stats`, { cache: "no-store" });
    if (!r.ok) return NextResponse.json([], { status: 200 });
    return NextResponse.json(await r.json());
  } catch {
    return NextResponse.json([], { status: 200 });
  }
}
