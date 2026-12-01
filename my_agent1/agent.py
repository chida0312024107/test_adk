import os
from datetime import datetime
from zoneinfo import ZoneInfo

from google.adk.models.lite_llm import LiteLlm
model=LiteLlm(model="ollama_chat/qwen3.5:9b", api_base="http://100.110.149.61:11434", think=False),

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# .env の MODEL_NAME を使う(未設定なら qwen3.5:9b)
MODEL_NAME = os.getenv("MODEL_NAME", "ollama_chat/qwen3.5:9b")

def get_current_time(city: str) -> dict:
    """指定された都市の現在時刻を返す。
    Args:
        city: 都市名(tokyo, london, new_york のいずれか)
    """
    zones = {
        "tokyo": "Asia/Tokyo",
        "london": "Europe/London",
        "new_york": "America/New_York",
    }
    tz = zones.get(city.lower().replace(" ", "_"))
    if tz is None:
        return {"status": "error", "error_message": f"{city} には対応していません。"}
    now = datetime.now(ZoneInfo(tz))
    return {"status": "success", "city": city, "time": now.strftime("%Y-%m-%d %H:%M:%S")}

def add_numbers(a: float, b: float) -> dict:
    """2つの数値を足し算する。
    Args:
        a: 1つ目の数
        b: 2つ目の数
    """
    return {"status": "success", "result": a + b}
root_agent = Agent(
    name="practice_agent",
    model=LiteLlm(model=MODEL_NAME),
    description="dl2 の Ollama で動く練習用エージェント",
    instruction=(
        "あなたは日本語で答えるアシスタントです。"
        "時刻を聞かれたら get_current_time を、"
        "計算を頼まれたら add_numbers を使って答えてください。"
    ),
    tools=[get_current_time, add_numbers],
)

