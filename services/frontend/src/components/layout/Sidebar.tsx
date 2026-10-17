"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import clsx from "clsx";

const NAV = [
  {
    label: "Batch Manager",
    href: "/batch-manager",
    icon: "📦",
  },
  {
    label: "Rule Management",
    href: "/rule-management",
    icon: "⚙️",
  },
  {
    label: "Ingest Data",
    href: "/ingest-data",
    icon: "📥",
  },
  {
    label: "AI Ingestion",
    href: "/ai-ingestion",
    icon: "🤖",
  },
  {
    label: "Ingestion Dashboard",
    href: "/ingestion-dashboard",
    icon: "📊",
  },
  {
    label: "Data Set Details",
    href: "/data-set-details",
    icon: "🗂️",
  },
  {
    label: "Smart Ingestion",
    href: "/smart-ingestion",
    icon: "✨",
  },
  {
    label: "ML Insights",
    href: "/ml-insights",
    icon: "🧠",
  },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-56 shrink-0 bg-gray-900 text-gray-100 flex flex-col">
      <div className="px-5 py-5 border-b border-gray-700">
        <p className="text-xs uppercase tracking-widest text-gray-400 mb-1">ESU Pipeline</p>
        <h1 className="text-sm font-semibold leading-tight">Financial Data Pipeline</h1>
      </div>
      <nav className="flex-1 py-4">
        {NAV.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={clsx(
              "flex items-center gap-3 px-5 py-3 text-sm transition-colors",
              pathname.startsWith(item.href)
                ? "bg-blue-600 text-white font-medium"
                : "text-gray-300 hover:bg-gray-800 hover:text-white"
            )}
          >
            <span>{item.icon}</span>
            {item.label}
          </Link>
        ))}
      </nav>
      <div className="px-5 py-3 border-t border-gray-700 text-xs text-gray-500">
        POC — No Auth
      </div>
    </aside>
  );
}
