import argparse
import json
import os
import re
import time
from copy import deepcopy

import mss
import ollama
import pydirectinput
import pygetwindow as gw
from PIL import Image

from prompts import PROMPT


MODEL_NAME = "qwen3-vl:8b-instruct"
WINDOW_TITLE = "cw1"
CAPTURE_DIR = "captures"
PAUSE_KEY = "p"
ACTION_HOLD_SECONDS = 0.5


def parse_json_from_model_text(text: str):
    text = (text or "").strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            return None
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            return None


def get_window_rect(title_keyword: str):
    windows = gw.getWindowsWithTitle(title_keyword)
    if not windows:
        raise RuntimeError(f"Window not found: {title_keyword}")
    win = windows[0]
    return win.left, win.top, win.width, win.height


def capture_window(title_keyword: str, image_path: str):
    left, top, width, height = get_window_rect(title_keyword)
    with mss.mss() as sct:
        monitor = {"left": left, "top": top, "width": width, "height": height}
        shot = sct.grab(monitor)
        img = Image.frombytes("RGB", shot.size, shot.rgb)
        img.save(image_path)
    return left, top, width, height


def normalize_action(payload: dict):
    """
    Normalize model output to runtime action schema:
      {"action": "hold_press|no_action", "keys": [...], "reason": "..."}
    Supports compare script style:
      {"sequence":[{"action":"hold|no_action","keys":[...]}], ...}
    """
    if not isinstance(payload, dict):
        raise ValueError("Model output is not a JSON object")

    if isinstance(payload.get("sequence"), list):
        if not payload["sequence"]:
            return {"action": "no_action", "keys": [], "reason": payload.get("reason", "")}
        step = payload["sequence"][0]
        if not isinstance(step, dict):
            raise ValueError("sequence[0] must be an object")
        raw_action = str(step.get("action", "")).strip().lower()
        raw_keys = step.get("keys") or []
        keys = [str(k).strip().lower() for k in raw_keys if str(k).strip()]
        if raw_action == "hold":
            return {"action": "hold_press", "keys": keys, "reason": payload.get("reason", "")}
        if raw_action == "no_action":
            return {"action": "no_action", "keys": [], "reason": payload.get("reason", "")}
        raise ValueError(f"Unknown sequence action: {raw_action}")

    raw_action = str(payload.get("action", "")).strip().lower()
    raw_keys = payload.get("keys") or []
    keys = [str(k).strip().lower() for k in raw_keys if str(k).strip()]
    if raw_action in {"hold_press", "hold"}:
        return {"action": "hold_press", "keys": keys, "reason": payload.get("reason", "")}
    if raw_action == "no_action":
        return {"action": "no_action", "keys": [], "reason": payload.get("reason", "")}
    raise ValueError(f"Unknown action: {raw_action}")


def apply_action(action: dict):
    act = action["action"]
    if act == "hold_press":
        keys = action.get("keys") or []
        if not keys:
            time.sleep(ACTION_HOLD_SECONDS)
            return
        for k in keys:
            pydirectinput.keyDown(str(k))
        time.sleep(ACTION_HOLD_SECONDS)
        for k in reversed(keys):
            pydirectinput.keyUp(str(k))
        return
    if act == "no_action":
        time.sleep(ACTION_HOLD_SECONDS)
        return
    raise ValueError(f"Unknown action: {act}")


def ask_model(model_name: str, base_messages: list[dict], image_path: str):
    messages = deepcopy(base_messages)
    messages.append({"role": "user", "images": [image_path]})
    response = ollama.chat(
        model=model_name,
        messages=messages,
    )
    return (response["message"]["content"] or "").strip()


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--window-title", default=WINDOW_TITLE)
    parser.add_argument("--model", default=MODEL_NAME)
    return parser.parse_args()


def main():
    args = parse_args()
    base_messages = [{"role": "system", "content": PROMPT}]

    os.makedirs(CAPTURE_DIR, exist_ok=True)
    frame = 0
    game_paused_by_us = False
    action = {"action": "no_action", "keys": [], "reason": "bootstrap"}

    def ensure_running():
        nonlocal game_paused_by_us
        if game_paused_by_us:
            pydirectinput.press(PAUSE_KEY)
            game_paused_by_us = False

    def ensure_paused():
        nonlocal game_paused_by_us
        if not game_paused_by_us:
            pydirectinput.press(PAUSE_KEY)
            game_paused_by_us = True

    print("starts after 5 seconds")
    time.sleep(5)
    print("mode: single-frame inference with PROMPT system message")

    while True:
        frame += 1
        tag = f"[frame {frame:06d}]"

        ensure_running()
        print(f"{tag} unpaused ({PAUSE_KEY}) before apply_action")
        _ = get_window_rect(args.window_title)
        apply_action(action)

        ensure_paused()
        print(f"{tag} paused ({PAUSE_KEY}) after action")

        ts = time.time_ns()
        image_path = os.path.join(CAPTURE_DIR, f"frame_{ts}.png")
        _ = capture_window(args.window_title, image_path)
        print(f"{tag} captured 1 frame: {image_path}")

        raw_output = ask_model(args.model, base_messages, image_path)
        print(f"{tag} model output: {raw_output}")

        parsed = parse_json_from_model_text(raw_output)
        if parsed is None:
            print(f"{tag} JSON parse failed; fallback to no_action")
            action = {"action": "no_action", "keys": [], "reason": "parse_failed"}
            continue

        try:
            action = normalize_action(parsed)
            print(f"{tag} normalized action: {action}")
        except Exception as e:
            print(f"{tag} action normalize failed ({e}); fallback to no_action")
            action = {"action": "no_action", "keys": [], "reason": "normalize_failed"}


if __name__ == "__main__":
    main()
