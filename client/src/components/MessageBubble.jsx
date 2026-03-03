import ReactMarkdown from "react-markdown";

export default function MessageBubble({ message }) {
  const isUser = message.role === "user";

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"} mb-4`}>
      {!isUser && (
        <div className="w-8 h-8 rounded-full bg-sage-400 flex items-center justify-center text-white text-sm font-bold mr-2 flex-shrink-0 mt-1">
          🌿
        </div>
      )}

      <div
        className={`max-w-[75%] rounded-2xl px-4 py-3 text-sm leading-relaxed ${
          isUser
            ? "bg-sage-500 text-white rounded-br-sm"
            : "bg-white border border-sage-100 text-gray-800 rounded-bl-sm shadow-sm"
        } ${message.error ? "bg-red-50 border-red-200 text-red-700" : ""}`}
      >
        {isUser ? (
          <p>{message.content}</p>
        ) : (
          <div className={`prose prose-sm max-w-none ${message.streaming ? "typing-cursor" : ""}`}>
            <ReactMarkdown>{message.content || " "}</ReactMarkdown>
          </div>
        )}
      </div>

      {isUser && (
        <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center text-gray-600 text-sm ml-2 flex-shrink-0 mt-1">
          👤
        </div>
      )}
    </div>
  );
}
