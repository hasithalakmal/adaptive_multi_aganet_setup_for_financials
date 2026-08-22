export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const TS = process.env.TRANSFORMATION_SERVICE_URL ?? "http://localhost:8003";

export async function GET(_req: NextRequest, { params }: { params: { txKey: string } }) {
  const r = await fetch(`${TS}/api/v1/transformations/${params.txKey}/script`);
  return NextResponse.json(await r.json(), { status: r.status });
}
