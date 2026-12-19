import express from "express";
import dotenv from "dotenv";
import { ChatGoogle } from "@langchain/google";
import { tool } from "@langchain/core/tools";
import { ToolNode } from "@langchain/langgraph/prebuilt";
import { MessagesAnnotation, StateGraph } from "@langchain/langgraph";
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
    description: "Simulate sending an email.",
    schema: z.object({
      email: z.string().email().describe("Recipient email address"),
      content: z.string().describe("Email content"),
    }),
  },
);

const additionTool = tool(
  ({ a, b }) => `Addition of ${a} and ${b} is ${a + b}.`,
  {
    name: "addition_tool",
    description: "Add two numbers.",
    schema: z.object({
      a: z.number().describe("First number"),
      b: z.number().describe("Second number"),
    }),
  },
);

const tools = [emailSendTool, additionTool];
const model = new ChatGoogle({
  model: "gemini-3.5-flash-lite",
}).bindTools(tools);

const toolNode = new ToolNode(tools);

const agent = async (state) => {
  const result = await model.invoke(state.messages);
  return { messages: [result] };
};

const shouldContinue = (state) => {
  const lastMessage = state.messages.at(-1);
  return lastMessage?.tool_calls?.length > 0 ? "tool_node" : "__end__";
};

const graph = new StateGraph(MessagesAnnotation)
  .addNode("agent", agent)
  .addNode("tool_node", toolNode)
  .addEdge("__start__", "agent")
  .addConditionalEdges("agent", shouldContinue)
  .addEdge("tool_node", "agent")
  .compile();

app.post("/chat", async (req, res, next) => {
  const prompt = req.body?.prompt;

  if (typeof prompt !== "string" || !prompt.trim()) {
    return res.status(400).json({
      error: "Request body must include a non-empty string prompt.",
    });
  }

  try {
    const result = await graph.invoke({
      messages: [{ role: "user", content: prompt }],
    });

    const finalMessage = result.messages.at(-1);
    if (!finalMessage) {
      return res.status(500).json({ error: "The agent returned no messages." });
    }

    return res.json({ answer: finalMessage.content });
  } catch (error) {
    next(error);
  }
});

app.use((error, req, res, next) => {
  console.error(error);
  res.status(500).json({
    error: "The agent could not process the request.",
  });
});

app.listen(port, () => {
  console.log(`LangGraph server started at port ${port}`);
});
