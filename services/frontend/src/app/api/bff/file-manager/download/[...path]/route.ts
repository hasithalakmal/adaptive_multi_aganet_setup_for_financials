export const dynamic = "force-dynamic";
import { NextRequest, NextResponse } from "next/server";

const FM = process.env.FILE_MANAGER_URL ?? "http://localhost:8001";

export async function GET(_req: NextRequest, { params }: { params: { path: string[] } }) {
  const r = await fetch(`${FM}/api/v1/download/${params.path.join("/")}`, { cache: "no-store" });
  if (!r.ok) return NextResponse.json({ detail: "File not found" }, { status: r.status });
  const headers = new Headers();
  const ct = r.headers.get("Content-Type");
  const cd = r.headers.get("Content-Disposition");
  if (ct) headers.set("Content-Type", ct);
  if (cd) headers.set("Content-Disposition", cd);
  return new NextResponse(r.body, { status: r.status, headers });
}
