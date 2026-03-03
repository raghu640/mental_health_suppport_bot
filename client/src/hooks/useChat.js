import { useState, useCallback, useRef } from "react";

export function useChat(token) {
  const [messages, setMessages] = useState([]);
  const [conversationId, setConversationId] = useState(null);
  const [isStreaming, setIsStreaming] = useState(false);
  const [crisisDetected, setCrisisDetected] = useState(false);
  const abortRef = useRef(null);

  const sendMessage = useCallback(
    async (userText) => {
      if (!userText.trim() || isStreaming) return;

      // Append user message immediately
      setMessages((prev) => [...prev, { role: "user", content: userText }]);
      setIsStreaming(true);
      setCrisisDetected(false);

      // Placeholder for streaming reply
      setMessages((prev) => [...prev, { role: "assistant", content: "", streaming: true }]);

      try {
        const params = new URLSearchParams({ message: userText });
        if (conversationId) params.append("conversation_id", conversationId);

        const controller = new AbortController();
        abortRef.current = controller;

        const res = await fetch(`/api/chat/stream?${params}`, {
          headers: { Authorization: `Bearer ${token}` },
          signal: controller.signal,
        });

        if (!res.ok) throw new Error("Stream request failed");

        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        let buffer = "";

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });

          const lines = buffer.split("\n");
          buffer = lines.pop(); // keep incomplete line

          for (const line of lines) {
            if (!line.startsWith("data: ")) continue;
            const chunk = line.slice(6);
            if (chunk === "[DONE]") {
              setIsStreaming(false);
              setMessages((prev) =>
                prev.map((m, i) =>
                  i === prev.length - 1 ? { ...m, streaming: false } : m
                )
              );
              return;
            }
            if (chunk.includes("988") || chunk.includes("Crisis")) {
              setCrisisDetected(true);
            }
            setMessages((prev) => {
              const updated = [...prev];
              const last = updated[updated.length - 1];
              updated[updated.length - 1] = { ...last, content: last.content + chunk };
              return updated;
            });
          }
        }
      } catch (err) {
        if (err.name !== "AbortError") {
          setMessages((prev) => {
            const updated = [...prev];
            updated[updated.length - 1] = {
              role: "assistant",
              content: "I'm sorry, something went wrong. Please try again.",
              streaming: false,
              error: true,
            };
            return updated;
          });
        }
      } finally {
        setIsStreaming(false);
      }
    },
    [token, conversationId, isStreaming]
  );

  const startNewConversation = useCallback(() => {
    setMessages([]);
    setConversationId(null);
    setCrisisDetected(false);
  }, []);

  return { messages, isStreaming, crisisDetected, sendMessage, startNewConversation };
}
