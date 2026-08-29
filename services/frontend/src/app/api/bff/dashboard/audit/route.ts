export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const DP = process.env.DATA_PROCESSOR_URL ?? "http://localhost:8004";

export async function GET(req: NextRequest) {
  const profile = req.nextUrl.searchParams.get("profile") ?? "phase1";
  try {
    const r = await fetch(`${DP}/api/v1/audit/profile?profile_name=${profile}`, {
      cache: "no-store",
    });
    if (!r.ok) {
      return NextResponse.json([], { status: 200 });
    }
    return NextResponse.json(await r.json());
  } catch {
    return NextResponse.json([], { status: 200 });
  }
}
