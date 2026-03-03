import { useState, useRef } from "react";
import Header from "../components/Header";
import ChatWindow from "../components/ChatWindow";
import CrisisAlert from "../components/CrisisAlert";
import { useAuth } from "../hooks/useAuth";
import { useChat } from "../hooks/useChat";

export default function ChatPage() {
  const { token, logout } = useAuth();
  const { messages, isStreaming, crisisDetected, sendMessage, startNewConversation } = useChat(token);
  const [input, setInput] = useState("");
  const textareaRef = useRef(null);

  const handleSend = () => {
    const text = input.trim();
    if (!text) return;
    setInput("");
    textareaRef.current?.focus();
    sendMessage(text);
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="flex flex-col h-screen bg-sage-50">
      <Header onNewChat={startNewConversation} onLogout={logout} />

      <div className="flex-1 flex flex-col overflow-hidden">
        {crisisDetected && <CrisisAlert />}

        <ChatWindow messages={messages} isStreaming={isStreaming} />

        {/* Disclaimer */}
        <div className="text-center px-4 py-1">
          <p className="text-xs text-gray-400">
            I'm a supportive AI companion, not a licensed therapist.{" "}
            <span className="font-medium">In crisis? Call/text 988.</span>
          </p>
        </div>

        {/* Input area */}
        <div className="bg-white border-t border-sage-100 px-4 py-3">
          <div className="max-w-2xl mx-auto flex items-end gap-2">
            <textarea
              ref={textareaRef}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Share what's on your mind..."
              rows={1}
              disabled={isStreaming}
              className="flex-1 resize-none rounded-xl border border-sage-200 focus:border-sage-400 focus:ring-1 focus:ring-sage-300 outline-none px-4 py-3 text-sm text-gray-700 placeholder-gray-400 max-h-32 overflow-y-auto disabled:opacity-60 transition-colors"
              style={{ minHeight: "48px" }}
              onInput={(e) => {
                e.target.style.height = "auto";
                e.target.style.height = Math.min(e.target.scrollHeight, 128) + "px";
              }}
            />
            <button
              onClick={handleSend}
              disabled={!input.trim() || isStreaming}
              className="bg-sage-500 hover:bg-sage-600 disabled:opacity-50 disabled:cursor-not-allowed text-white rounded-xl px-4 py-3 text-sm font-medium transition-colors flex-shrink-0"
            >
              {isStreaming ? (
                <svg className="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
                </svg>
              ) : (
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                </svg>
              )}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
