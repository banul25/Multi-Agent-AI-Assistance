import { Box, Typography, Button } from "@mui/material";

export default function Sidebar({ onQuestion, onClear }) {
  const questions = [
    "What is your refund policy?",
    "Tell me about Smart Laptop X1",
    "What is the warranty?",
    "How long is shipping?",
    "What products do you sell?",
  ];

  return (
    <Box
      sx={{
        width: 260,
        bgcolor: "#202123",
        color: "white",
        p: 2,
        height: "100vh",
      }}
    >
      <Typography variant="h5" mb={3}>
        🤖 TechMart AI
      </Typography>

      <Button
        fullWidth
        variant="contained"
        sx={{ mb: 3 }}
        onClick={onClear}
      >
        + New Chat
      </Button>

      <Typography variant="subtitle1" mb={2}>
        Quick Questions
      </Typography>

      {questions.map((q) => (
        <Button
          key={q}
          fullWidth
          variant="outlined"
          sx={{ mb: 1, color: "white", borderColor: "gray" }}
          onClick={() => onQuestion(q)}
        >
          {q}
        </Button>
      ))}
    </Box>
  );
}