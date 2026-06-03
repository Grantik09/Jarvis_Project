from pathlib import Path
from collections import defaultdict

files = """
agents\\agent_manager.py
agents\\base_agent.py
agents\\coding_agent.py
agents\\planner_agent.py
agents\\research_agent.py
agents\\security_agent.py
agents\\vision_agent.py
agent_tools\\browser_actions.py
agent_tools\\memory_actions.py
agent_tools\\system_actions.py
agent_tools\\vision_actions.py
automation\\autonomous_executor.py
automation\\execution_memory.py
automation\\task_executor.py
automation\\task_planner.py
automation\\workflow_manager.py
commander\\commander.py
commander\\executor.py
commander\\planner.py
commander\\report_builder.py
commander\\verifier.py
core\\brain.py
core\\config.py
core\\register_tools.py
core\\router.py
core\\tool_registry.py
desktop\\desktop_manager.py
desktop\\keyboard_controller.py
desktop\\mouse_controller.py
desktop\\window_controller.py
knowledge\\document_chunker.py
knowledge\\document_indexer.py
knowledge\\document_loader.py
knowledge\\knowledge_manager.py
knowledge\\rag_manager.py
knowledge\\retriever.py
learning\\habit_detector.py
learning\\learning_manager.py
learning\\recommendation_engine.py
learning\\usage_tracker.py
learning\\workflow_memory.py
memory\\conversation_memory.py
memory\\memory.py
memory\\memory_categories.py
memory\\memory_cleaner.py
memory\\memory_manager.py
memory\\memory_scorer.py
memory\\semantic_memory.py
operator\\action_executor.py
operator\\desktop_operator.py
operator\\operator_agent.py
operator\\task_recorder.py
realtime\\background_listener.py
realtime\\event_system.py
realtime\\realtime_manager.py
realtime\\state_manager.py
realtime\\task_queue.py
reports\\report_generator.py
tools\\browser_ai_tool.py
tools\\browser_tool.py
tools\\clipboard_tool.py
tools\\file_tool.py
tools\\monitor_tool.py
tools\\pdf_tool.py
tools\\system_tool.py
tools\\tool_manager.py
vision\\ocr.py
vision\\screenshot.py
vision\\vision_manager.py
voice\\speech_to_text.py
voice\\text_to_speech.py
voice\\wake_word.py
main.py
""".strip().splitlines()

tree = defaultdict(list)

for f in files:
    p = Path(f)
    if len(p.parts) == 1:
        tree["root"].append(p.name)
    else:
        tree[p.parts[0]].append(p.parts[-1])

for folder in sorted(k for k in tree if k != "root"):
    print(f"├── {folder}/")
    for i, file in enumerate(sorted(tree[folder])):
        last = i == len(tree[folder]) - 1
        print(f"│   {'└──' if last else '├──'} {file}")

for file in tree["root"]:
    print(f"├── {file}")