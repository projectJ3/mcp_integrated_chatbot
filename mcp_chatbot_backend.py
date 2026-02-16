# =============================
# BACKEND - CLEAN STABLE VERSION
# =============================

from dotenv import load_dotenv
import os
import asyncio
import threading
from typing import TypedDict, Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages
from langchain_groq import ChatGroq

load_dotenv()

# =============================
# 1️⃣ Load API Key
# =============================

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found")

# =============================
# 2️⃣ Model Setup (FREE MODEL)
# =============================

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    streaming=False,
    groq_api_key=groq_api_key,
)

# =============================
# 3️⃣ Define State
# =============================

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# =============================
# 4️⃣ Agent Node
# =============================

async def agent_node(state: AgentState):
    response = await llm.ainvoke(state["messages"])
    return {"messages": [response]}

# =============================
# 5️⃣ Build Graph (NO MEMORY)
# =============================

builder = StateGraph(AgentState)

builder.add_node("agent", agent_node)
builder.set_entry_point("agent")
builder.set_finish_point("agent")

chatbot = builder.compile()

# =============================
# 6️⃣ Thread Utilities (Dummy for UI)
# =============================

def retrieve_all_threads():
    return []

# =============================
# 7️⃣ Async Background Loop
# =============================

_loop = asyncio.new_event_loop()

def _start_loop(loop):
    asyncio.set_event_loop(loop)
    loop.run_forever()

threading.Thread(target=_start_loop, args=(_loop,), daemon=True).start()

def submit_async_task(coro):
    return asyncio.run_coroutine_threadsafe(coro, _loop)