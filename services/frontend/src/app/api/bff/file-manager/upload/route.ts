export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const FM = process.env.FILE_MANAGER_URL ?? "http://localhost:8001";

export async function POST(req: NextRequest) {
  const formData = await req.formData();
  const r = await fetch(`${FM}/api/v1/upload`, {
    method: "POST",
    body: formData,
  });
  return NextResponse.json(await r.json(), { status: r.status });
}
