import express from "express";
import dotenv from "dotenv";
import { ChatGoogle } from "@langchain/google";
import { createAgent } from "langchain";
import { tool } from "@langchain/core/tools";
import { z } from "zod";

dotenv.config();

const app = express();
const port = process.env.PORT || 8000;

app.use(express.json());

const emailSendTool = tool(
  ({ email, content }) =>
    `Email sending is simulated: would send "${content}" to ${email}.`,
  {
    name: "email_send_tool",
    description: "Demonstration tool that simulates sending an email.",
    schema: z.object({
      email: z.string().email().describe("Recipient email address"),
      content: z.string().describe("Email content"),
    }),
  },
);

const additionTool = tool(
  ({ a, b }) => String(a + b),
  {
    name: "addition_tool",
    description: "Add two numbers and return their sum.",
    schema: z.object({
      a: z.number(),
      b: z.number(),
    }),
  },
);

const model = new ChatGoogle({
  model: "gemini-3.5-flash-lite",
});

const agent = createAgent({
  model,
  tools: [emailSendTool, additionTool],
});

app.post("/chat", async (req, res) => {
  const { prompt } = req.body ?? {};

  if (typeof prompt !== "string" || !prompt.trim()) {
    return res.status(400).json({
      error: "Request body must include a non-empty string prompt.",
    });
  }

  const result = await agent.invoke({
    messages: [
      {
        role: "user",
        content: prompt,
      },
    ],
  });

  const finalMessage = result.messages.at(-1);
  if (!finalMessage) {
    throw new Error("The agent returned no messages.");
  }

  return res.json({
    answer: finalMessage.content,
  });
});

app.listen(port, () => {
  console.log(`Server started at port: ${port}`);
});
