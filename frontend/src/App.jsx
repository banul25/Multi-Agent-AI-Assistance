import { useState, useEffect, useRef } from "react";
import axios from "axios";

import Sidebar from "./components/Sidebar";
import ChatInput from "./components/ChatInput";
import ChatMessage from "./components/ChatMessage";

import {
  Box,
  Container,
  Paper,
  Typography,
  CircularProgress,
} from "@mui/material";

function App() {
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  const askQuestion = async () => {
    if (!query.trim()) return;

    const currentQuery = query;

    setMessages((prev) => [
      ...prev,
      {
        sender: "user",
        text: currentQuery,
        time: new Date().toLocaleTimeString([], {
          hour: "2-digit",
          minute: "2-digit",
        }),
      },
    ]);

    setQuery("");
    setLoading(true);

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/chat",
        {
          query: currentQuery,
        }
      );

      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          agent: res.data.agent,
          text: res.data.response,
          time: new Date().toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit",
          }),
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          agent: "Error",
          text: "Unable to connect to backend.",
          time: new Date().toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit",
          }),
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box display="flex">

      <Sidebar
        onQuestion={setQuery}
        onClear={() => setMessages([])}
      />

      <Container maxWidth="md" sx={{ py: 4 }}>

        <Typography
          variant="h4"
          align="center"
          gutterBottom
        >
          🤖 TechMart AI Assistant
        </Typography>

        <Paper elevation={4} sx={{ p: 3 }}>

          <ChatInput
            query={query}
            setQuery={setQuery}
            askQuestion={askQuestion}
            loading={loading}
          />

          {loading && (
            <Box textAlign="center" mt={3}>
              <CircularProgress />
              <Typography mt={1}>
                Thinking...
              </Typography>
            </Box>
          )}

          <Box mt={3}>
            {messages.map((msg, index) => (
              <ChatMessage
                key={index}
                msg={msg}
              />
            ))}
          </Box>

          <div ref={bottomRef}></div>

        </Paper>

      </Container>

    </Box>
  );
}

export default App;