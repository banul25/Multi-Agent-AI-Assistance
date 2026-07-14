import {
  Box,
  Paper,
  Typography,
  Chip,
} from "@mui/material";

import SmartToyIcon from "@mui/icons-material/SmartToy";
import ReactMarkdown from "react-markdown";

export default function ChatMessage({ msg }) {
  return (
    <Box
      display="flex"
      justifyContent={
        msg.sender === "user"
          ? "flex-end"
          : "flex-start"
      }
      mb={2}
    >
      <Paper
        sx={{
          p: 2,
          maxWidth: "75%",
          borderRadius: 3,
          bgcolor:
            msg.sender === "user"
              ? "#1976d2"
              : "#f5f5f5",
          color:
            msg.sender === "user"
              ? "white"
              : "black",
        }}
      >
        {msg.sender === "bot" && (
          <Chip
            icon={<SmartToyIcon />}
            label={msg.agent}
            color="primary"
            sx={{ mb: 1 }}
          />
        )}

        <ReactMarkdown>{msg.text}</ReactMarkdown>

        <Typography
          variant="caption"
          display="block"
          textAlign="right"
          mt={1}
        >
          {msg.time}
        </Typography>
      </Paper>
    </Box>
  );
}