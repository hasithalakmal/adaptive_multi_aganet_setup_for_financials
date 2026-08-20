"use client";
import { PieChart as RechartsPie, Pie, Cell, Tooltip, Legend, ResponsiveContainer } from "recharts";

const COLORS = ["#22c55e", "#ef4444", "#f59e0b", "#3b82f6", "#8b5cf6"];

interface PieDataItem {
  name: string;
  value: number;
}

interface PieChartProps {
  data: PieDataItem[];
  title?: string;
}

export default function PieChart({ data, title }: PieChartProps) {
  return (
    <div className="flex flex-col items-center gap-2">
      {title && <h3 className="text-sm font-medium text-gray-700">{title}</h3>}
      <ResponsiveContainer width="100%" height={260}>
        <RechartsPie>
          <Pie
            data={data}
            dataKey="value"
            nameKey="name"
            cx="50%"
            cy="50%"
            outerRadius={90}
            label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
            labelLine={false}
          >
            {data.map((_, index) => (
              <Cell key={index} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip formatter={(value: number) => [value, "Count"]} />
          <Legend />
        </RechartsPie>
      </ResponsiveContainer>
    </div>
  );
}
