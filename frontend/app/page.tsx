import { ChatInterface } from "@/components/chat/ChatInterface";

export default function Home() {
    return (
        <main className="flex min-h-screen flex-col items-center justify-start bg-gray-50 p-4 md:p-8">
            <div className="w-full max-w-4xl flex items-center justify-between font-mono text-sm mb-4">
                <h1 className="text-xl font-bold text-gray-800">Legacy ERP AI Assistant</h1>
                <div className="text-xs text-gray-500">Powered by LangChain & MCP</div>
            </div>
            <ChatInterface />
        </main>
    );
}
