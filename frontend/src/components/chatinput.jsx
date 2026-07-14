import { Box, TextField, Button } from "@mui/material";

export default function ChatInput({
  query,
  setQuery,
  askQuestion,
  loading,
}) {
  return (
    <Box mb={3}>
      <TextField
        fullWidth
        multiline
        rows={3}
        label="Ask your question"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            askQuestion();
          }
        }}
      />

      <Box textAlign="center" mt={2}>
        <Button
          variant="contained"
          onClick={askQuestion}
          disabled={loading}
        >
          Ask
        </Button>
      </Box>
    </Box>
  );
}