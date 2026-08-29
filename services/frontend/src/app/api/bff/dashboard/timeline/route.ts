export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const FA = process.env.FINANCIAL_API_URL ?? "http://localhost:8006";

export async function GET(req: NextRequest) {
  const profile = req.nextUrl.searchParams.get("profile") ?? "phase1";
  try {
    const r = await fetch(`${FA}/api/v1/dashboard/timeline?profile=${profile}`, {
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
