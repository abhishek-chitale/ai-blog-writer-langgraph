from app.models.schemas import Task, Plan

def test_task_schema():
    task = Task(
        id=1, section="Introduction", goal="Explain topic",
        bullets=["A", "B", "C"], target_words=200
    )
    assert task.id == 1

def test_plan_schema():
    plan = Plan(
        title="Test Blog", audience="Developers",
        tone="Technical", tasks=[]
    )
    assert plan.title == "Test Blog"
