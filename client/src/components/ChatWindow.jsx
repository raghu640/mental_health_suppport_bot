import { useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble";

const WELCOME_MSG = {
  role: "assistant",
  content:
    "Hello, I'm glad you're here. 🌿 This is a safe space to share what's on your mind.\n\nHow are you feeling today?",
};

export default function ChatWindow({ messages, isStreaming }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const allMessages = messages.length === 0 ? [WELCOME_MSG] : messages;

  return (
    <div className="flex-1 overflow-y-auto p-4 chat-scroll bg-sage-50">
      <div className="max-w-2xl mx-auto">
        {allMessages.map((msg, i) => (
          <MessageBubble key={i} message={msg} />
        ))}

        {isStreaming && messages.length > 0 && !messages[messages.length - 1]?.streaming && (
          <div className="flex justify-start mb-4">
            <div className="w-8 h-8 rounded-full bg-sage-400 flex items-center justify-center text-white text-sm mr-2 mt-1">
              🌿
            </div>
            <div className="bg-white border border-sage-100 rounded-2xl rounded-bl-sm px-4 py-3 shadow-sm">
              <div className="flex gap-1">
                <span className="w-2 h-2 bg-sage-400 rounded-full animate-bounce [animation-delay:0ms]" />
                <span className="w-2 h-2 bg-sage-400 rounded-full animate-bounce [animation-delay:150ms]" />
                <span className="w-2 h-2 bg-sage-400 rounded-full animate-bounce [animation-delay:300ms]" />
              </div>
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>
    </div>
  );
}
