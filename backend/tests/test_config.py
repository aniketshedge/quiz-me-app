from app.config import Settings


def test_default_provider_order_and_models(monkeypatch):
    for name in (
        "LLM_PROVIDER_1",
        "LLM_PROVIDER_2",
        "MODEL_TOPIC_GUARDRAIL",
        "MODEL_QUIZ_GENERATION",
        "MODEL_SHORT_GRADING",
    ):
        monkeypatch.delenv(name, raising=False)

    settings = Settings.from_env()

    assert settings.llm_provider_order == ["gemini", "openai"]
    assert settings.model_topic_guardrail == "gpt-5-nano"
    assert settings.model_quiz_generation == "gpt-5.6-luna"
    assert settings.model_short_grading == "gpt-5.6-luna"
    assert settings.get_task_model("gemini", "topic_guardrail") == "gemini-2.5-flash-lite"
    assert settings.get_task_model("gemini", "quiz_generation") == "gemini-3.5-flash"
    assert settings.get_task_model("gemini", "short_grading") == "gemini-2.5-flash-lite"


def test_provider_specific_model_overrides(monkeypatch):
    monkeypatch.setenv("GEMINI_MODEL_QUIZ_GENERATION", "gemini-3.5-flash")
    monkeypatch.setenv("OPENAI_MODEL_QUIZ_GENERATION", "gpt-5.6-luna")

    settings = Settings.from_env()

    assert settings.get_task_model("gemini", "quiz_generation") == "gemini-3.5-flash"
    assert settings.get_task_model("openai", "quiz_generation") == "gpt-5.6-luna"
