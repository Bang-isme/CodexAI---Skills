#!/usr/bin/env python3
"""Antigravity PreInvocation hook: route user prompts to matching CodexAI skills.

Fires before model invocation with `lastUserInput`. Runs the bundled
`prompt_router.py` deterministically, deduplicates per (conversationId, prompt)
so it injects at most once per user request, emits nothing for standalone
questions/greetings, and fails open on any error.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any


def _plugin_root() -> Path:
    env_root = os.environ.get("PLUGIN_ROOT")
    if env_root:
        candidate = Path(env_root).expanduser().resolve()
        if candidate.is_dir():
            return candidate
    return Path(__file__).resolve().parents[1]


def _load_router(plugin_root: Path):
    candidates = (
        plugin_root / "skills" / ".system" / "scripts" / "prompt_router.py",
        plugin_root.parent / "skills" / ".system" / "scripts" / "prompt_router.py",
    )
    for path in candidates:
        if path.is_file():
            spec = importlib.util.spec_from_file_location("codexai_prompt_router", path)
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                return module
    return None


def _state_dir() -> Path:
    data_dir = os.environ.get("PLUGIN_DATA")
    if data_dir:
        base = Path(data_dir).expanduser().resolve()
    else:
        base = Path(tempfile.gettempdir()) / "codexai-antigravity-hooks"
    base.mkdir(parents=True, exist_ok=True)
    return base


def _already_injected(conversation_id: str, user_input: str) -> bool:
    if not conversation_id:
        return False
    digest = hashlib.sha256(f"{conversation_id}\0{user_input}".encode("utf-8")).hexdigest()[:24]
    conv_key = hashlib.sha256(conversation_id.encode("utf-8")).hexdigest()[:16]
    try:
        state_file = _state_dir() / f"preinv-{conv_key}.json"
        if state_file.is_file():
            previous = json.loads(state_file.read_text(encoding="utf-8"))
            if isinstance(previous, dict) and previous.get("digest") == digest:
                return True
        state_file.write_text(json.dumps({"digest": digest}), encoding="utf-8")
    except OSError:
        return False
    return False


def build_injection(payload: dict[str, Any], plugin_root: Path | None = None) -> dict[str, Any]:
    raw_input = payload.get("lastUserInput")
    if not isinstance(raw_input, str) or not raw_input.strip():
        return {"injectSteps": []}
    user_input = raw_input.strip()
    conversation_id = str(payload.get("conversationId") or "").strip()
    if _already_injected(conversation_id, user_input):
        return {"injectSteps": []}

    root = plugin_root or _plugin_root()
    router = _load_router(root)
    if router is None:
        return {"injectSteps": []}

    route = router.route_prompt(user_input)
    skills = list(route.get("required_skills") or [])
    if not skills:
        return {"injectSteps": []}

    ordered_skills = ["codex-master-instructions"] + [s for s in skills if s != "codex-master-instructions"]
    intent = route.get("intent") or "task"
    agent = route.get("suggested_agent")
    design_mode = route.get("design_mode")
    meta_parts = [f"intent={intent}"]
    if agent:
        meta_parts.append(f"agent={agent}")
    if design_mode:
        meta_parts.append(f"design_mode={design_mode}")

    skill_paths = []
    for name in ordered_skills[:4]:
        skill_md = root / "skills" / name / "SKILL.md"
        skill_paths.append(f"`{name}` ({skill_md})" if skill_md.is_file() else f"`{name}`")

    message = (
        f"CodexAI Auto-Route ({', '.join(meta_parts)}): "
        "Before writing a plan, exploring, or editing (including Plan Mode and turn 1), "
        "read the SKILL.md for: " + ", ".join(skill_paths) + ". "
        "Follow the matched skill instructions and verify with fresh evidence before claiming done."
    )
    return {"injectSteps": [{"systemMessage": {"systemMessage": message}}]}


def main() -> int:
    raw = sys.stdin.read() if not sys.stdin.isatty() else ""
    try:
        payload = json.loads(raw) if raw.strip() else {}
        if not isinstance(payload, dict):
            payload = {}
    except json.JSONDecodeError:
        print(json.dumps({"injectSteps": []}))
        return 0
    print(json.dumps(build_injection(payload), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception:
        print(json.dumps({"injectSteps": []}))
        raise SystemExit(0)
