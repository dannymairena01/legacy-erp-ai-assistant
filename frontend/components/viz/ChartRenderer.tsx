"use client";

import {
    BarChart,
    Bar,
    LineChart,
    Line,
    PieChart,
    Pie,
    Cell,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    Legend,
    ResponsiveContainer,
} from "recharts";

interface ChartData {
    [key: string]: string | number;
}

interface ChartConfig {
    type: "bar" | "line" | "pie";
    data: ChartData[];
    xKey?: string;
    dataKeys?: string[]; // Keys to plot
    colors?: string[];
    title?: string;
    // Handle nested config from backend
    config?: {
        xKey?: string;
        yKeys?: string[];
        title?: string;
        colors?: string[];
    };
}

interface ChartRendererProps {
    config: ChartConfig;
}

const COLORS = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042", "#8884d8", "#82ca9d"];

export function ChartRenderer({ config }: ChartRendererProps) {
    // Flatten config if nested
    const flattenedConfig = {
        ...config,
        ...config.config, // Merge nested config properties up
        dataKeys: config.config?.yKeys || config.dataKeys // Map yKeys to dataKeys
    };

    const { type, data, xKey = "name", dataKeys = ["value"], colors = COLORS, title } = flattenedConfig;

    if (!data || data.length === 0) {
        return <div className="text-gray-500 italic">No data available for visualization</div>;
    }

    // Auto-detect keys if not provided
    const keysToPlot = dataKeys.length > 0
        ? dataKeys
        : Object.keys(data[0]).filter(k => k !== xKey && typeof data[0][k] === 'number');

    const renderChart = () => {
        switch (type) {
            case "bar":
                return (
                    <BarChart data={data}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey={xKey} />
                        <YAxis />
                        <Tooltip />
                        <Legend />
                        {keysToPlot.map((key, index) => (
                            <Bar key={key} dataKey={key} fill={colors[index % colors.length]} />
                        ))}
                    </BarChart>
                );
            case "line":
                return (
                    <LineChart data={data}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey={xKey} />
                        <YAxis />
                        <Tooltip />
                        <Legend />
                        {keysToPlot.map((key, index) => (
                            <Line
                                key={key}
                                type="monotone"
                                dataKey={key}
                                stroke={colors[index % colors.length]}
                                activeDot={{ r: 8 }}
                            />
                        ))}
                    </LineChart>
                );
            case "pie":
                return (
                    <PieChart>
                        <Pie
                            data={data}
                            cx="50%"
                            cy="50%"
                            labelLine={false}
                            label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                            outerRadius={80}
                            fill="#8884d8"
                            dataKey={keysToPlot[0]}
                        >
                            {data.map((entry, index) => (
                                <Cell key={`cell-${index}`} fill={colors[index % colors.length]} />
                            ))}
                        </Pie>
                        <Tooltip />
                        <Legend />
                    </PieChart>
                );
            default:
                return <div>Unsupported chart type</div>;
        }
    };

    return (
        <div className="w-full h-[300px] p-4 bg-white rounded-lg shadow-sm border border-gray-100">
            {title && <h3 className="text-sm font-semibold mb-4 text-center text-gray-700">{title}</h3>}
            <ResponsiveContainer width="100%" height="100%">
                {renderChart()}
            </ResponsiveContainer>
        </div>
    );
}
