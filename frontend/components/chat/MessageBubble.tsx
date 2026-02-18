"use client";

import React from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { cn } from "@/lib/utils";
import { User, Bot } from "lucide-react";
import { ChartRenderer } from "../viz/ChartRenderer";

export interface Message {
    id: string;
    role: "user" | "assistant";
    content: string;
    timestamp: Date;
}

interface MessageBubbleProps {
    message: Message;
}

export function MessageBubble({ message }: MessageBubbleProps) {
    const isUser = message.role === "user";

    // Simple heuristic to extract chart config from markdown code blocks
    // Look for ```json containing "type": "bar"|"line"|"pie"
    const extractChartConfig = (content: string) => {
        // More robust regex: items inside ```json ... ``` or just ``` ... ``` if it looks like JSON
        // Capture inner content handling optional 'json' tag and newlines
        const codeBlockRegex = /```(?:json)?\s*([\s\S]*?)\s*```/g;

        let match;
        while ((match = codeBlockRegex.exec(content)) !== null) {
            try {
                const candidate = match[1].trim();
                // Basic check if it looks like a JSON object
                if (candidate.startsWith('{') && candidate.endsWith('}')) {
                    const parsed = JSON.parse(candidate);
                    // Verify it has the expected chart fields
                    if (parsed.type && ['bar', 'line', 'pie', 'auto'].includes(parsed.type) && parsed.data) {
                        return parsed;
                    }
                }
            } catch (e) {
                // Continue searching if this block wasn't valid JSON chart config
            }
        }
        return null;
    };

    const chartConfig = !isUser ? extractChartConfig(message.content) : null;

    // Remove the chart config from the text so we don't show it twice (optional, but cleaner)
    // For now, let's keep it in the text or maybe hide it? 
    // Let's keep it visible in the debug phase or for clarity that "code was generated".
    // Actually, standard behavior is usually to show the "thought" or the code.

    return (
        <div
            className={cn(
                "flex w-full mb-6",
                isUser ? "justify-end" : "justify-start"
            )}
        >
            <div
                className={cn(
                    "flex max-w-[80%] md:max-w-[70%]",
                    isUser ? "flex-row-reverse" : "flex-row"
                )}
            >
                {/* Avatar */}
                <div
                    className={cn(
                        "flex-shrink-0 h-8 w-8 rounded-full flex items-center justify-center mx-2",
                        isUser ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground"
                    )}
                >
                    {isUser ? <User size={18} /> : <Bot size={18} />}
                </div>

                {/* Message Content */}
                <div
                    className={cn(
                        "p-4 rounded-lg shadow-sm overflow-hidden",
                        isUser
                            ? "bg-primary text-primary-foreground rounded-tr-none"
                            : "bg-white border border-gray-100 rounded-tl-none"
                    )}
                >
                    <div className="prose prose-sm dark:prose-invert max-w-none break-words">
                        <ReactMarkdown remarkPlugins={[remarkGfm]}>
                            {message.content}
                        </ReactMarkdown>
                    </div>

                    {/* Render Chart if detected */}
                    {chartConfig && (
                        <div className="mt-4 bg-white p-2 rounded border border-gray-100">
                            <div className="text-xs text-muted-foreground mb-2">Generated Visualization:</div>
                            <ChartRenderer config={chartConfig} />
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
}
