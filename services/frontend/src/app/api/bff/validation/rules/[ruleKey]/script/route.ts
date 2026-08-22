export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const VS = process.env.VALIDATION_SERVICE_URL ?? "http://localhost:8002";

export async function GET(_req: NextRequest, { params }: { params: { ruleKey: string } }) {
  const r = await fetch(`${VS}/api/v1/rules/${params.ruleKey}/script`);
  return NextResponse.json(await r.json(), { status: r.status });
}
