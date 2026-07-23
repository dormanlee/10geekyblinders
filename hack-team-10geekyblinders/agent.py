from google.adk.workflow import Workflow
from google.adk.events.request_input import RequestInput
from google.adk.events.event import Event
from google.adk.agents.context import Context
from google.genai import types


async def initial_step(ctx: Context, node_input: types.Content) -> str:
    """Process incoming user prompt."""
    user_text = ""
    if hasattr(node_input, "parts") and node_input.parts:
        user_text = node_input.parts[0].text
    else:
        user_text = str(node_input)
    return f"Processed request: {user_text}"


async def human_review_step(ctx: Context, node_input: str):
    """Human-in-the-loop (HITL) step requiring user confirmation/input."""
    if not ctx.resume_inputs or "user_approval" not in ctx.resume_inputs:
        yield RequestInput(
            interrupt_id="user_approval",
            message=f"Human Review Required: Do you approve proceeding with '{node_input}'? (yes/no/feedback)",
        )
        return

    user_reply = ctx.resume_inputs["user_approval"]
    yield Event(output=f"User feedback received: {user_reply}")


async def final_step(ctx: Context, node_input: str):
    """Final node formatting response output for UI/caller."""
    result_text = f"Workflow complete. Final status: {node_input}"
    yield Event(
        content=types.Content(
            role="model", parts=[types.Part.from_text(text=result_text)]
        )
    )
    yield Event(output=result_text)


# ADK 2.0 Graph Workflow API Definition
root_agent = Workflow(
    name="hack_team_10geekyblinders_workflow",
    description="ADK 2.0 Graph Workflow with Function Nodes and Human-in-the-Loop",
    edges=[
        ("START", initial_step),
        (initial_step, human_review_step),
        (human_review_step, final_step),
    ],
)
