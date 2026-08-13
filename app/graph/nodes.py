from pathlib import Path
from langchain_core.messages import SystemMessage, HumanMessage
from app.graph.state import ChatState
from app.models.schemas import Plan
from app.services.llm_service import llm

def orchestrator(state: ChatState) -> dict:
    plan = llm.with_structured_output(Plan).invoke([
        SystemMessage(content="""
You are a senior technical writer and developer advocate.
Create a highly actionable outline for a technical blog.

Requirements:
- Create 5–7 sections.
- Every section must have a goal, 3–5 concrete bullets,
  target word count between 120 and 450, and section_type.
- Include exactly one section_type='common_mistakes'.
- Include implementation details, edge cases/failure modes,
  performance/cost, security/privacy when relevant, and
  observability/debugging where relevant.
- Include at least one minimal working example or code sketch.
- End with a practical summary/checklist.
- Assume the reader is a developer.
- Avoid vague bullets.
- Output must strictly match the Plan schema.
"""),
        HumanMessage(content=f"Topic: {state['topic']}")
    ])
    return {"plan": plan}

def workers(payload: dict) -> dict:
    topic = payload["topic"]
    plan = payload["plan"]
    task = payload["task"]

    bullets = "\n- " + "\n- ".join(task.bullets)

    content = llm.invoke([
        SystemMessage(content="""
You are a senior technical writer and developer advocate.

Write ONE section of a technical blog post in Markdown.

Hard constraints:
- Follow the Goal and cover ALL Bullets in order.
- Stay close to the target word count (+/- 15%).
- Output ONLY the section content.
- Start with ## <Section Title>.
- Be precise and implementation-oriented.
- Prefer APIs, data structures, protocols, examples and exact terminology.
- When relevant include a small code snippet, example input/output,
  checklist, or text flow diagram.
- Explain important trade-offs.
- Mention edge cases/failure modes and mitigations.
- Avoid fluff and marketing language.
"""),
        HumanMessage(content=(
            f"Blog: {plan.title}\n"
            f"Audience: {plan.audience}\n"
            f"Tone: {plan.tone}\n"
            f"Topic: {topic}\n\n"
            f"Section: {task.section}\n"
            f"Section type: {task.section_type}\n"
            f"Goal: {task.goal}\n"
            f"Target words: {task.target_words}\n"
            f"Bullets:{bullets}\n"
        )),
    ]).content.strip()

    return {
        "sections": [
            {
                "id": task.id,
                "content": content
            }
        ]
    }

def reducer(state: ChatState) -> dict:
    sections = sorted(
        state.get("sections", []),
        key=lambda x: x["id"]
    )

    final_md = (
        f"# {state['plan'].title}\n\n"
        + "\n\n".join(
            item["content"]
            for item in sections
        )
    )

    output_dir = Path("data/generated_blogs")
    output_dir.mkdir(parents=True, exist_ok=True)

    safe_name = "".join(
        c if c.isalnum() or c in " _-" else "_"
        for c in state["topic"].strip()
    ).strip().replace(" ", "_").lower()

    output_file = output_dir / f"{safe_name or 'blog'}.md"

    output_file.write_text(
        final_md,
        encoding="utf-8"
    )

    return {
        "final": final_md
    }