# Mocked-network tests for grader.py (both providers, grading + generation).
# Run: python tests/test_grader.py  (needs `requests`)
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "llm_answer_grader"))
import grader

class Resp:
    def __init__(self, status, data): self.status_code, self._d, self.text = status, data, json.dumps(data)
    def json(self): return self._d

calls = []
def fake_post(responses):
    it = iter(responses)
    def _post(url, headers, body, config):
        calls.append((url, json.loads(json.dumps(body))))
        return next(it)
    return _post

profile = {"name": "P", "card_fields": ["Structure", "Examples"], "grading_instructions": "GI",
           "generation_instructions": "GEN-INSTR", "generate": True}
fields = {"Structure": "y = place", "Examples": "a | b", "Notes": "ignored"}
cfg = {"provider": "anthropic", "api_key": "k", "model": "m1", "adaptive_thinking": True}
grading_json = {"verdict": "correct", "score": 97, "corrected_version": "", "feedback": [], "alternatives": [], "suggested_rating": "easy"}

m = grader.build_generation_message(profile, fields, ["old q1", "old q2"])
assert "GEN-INSTR" in m and "Structure: y = place" in m and "Notes" not in m and "- old q1" in m, m
assert "Recently" not in grader.build_generation_message(profile, fields, [])
assert grader.DEFAULT_GENERATION_INSTRUCTIONS in grader.build_generation_message({}, fields)

plain = grader.build_user_message(profile, fields, "ATT")
assert "Question shown" not in plain and plain.endswith("Learner's answer:\nATT")
gm = grader.build_user_message(profile, fields, "ATT", generated={"question": "GQ", "reference_answer": "GA"})
assert "Question shown: GQ" in gm and "Reference answer: GA" in gm and gm.endswith("ATT"), gm

grader._post = fake_post([Resp(200, {"model": "m1-x", "stop_reason": "end_turn",
    "content": [{"type": "thinking"}, {"type": "text", "text": json.dumps({"question": " Q? ", "reference_answer": "A."})}]})])
assert grader.generate(cfg, profile, fields, ["r"]) == {"question": "Q?", "reference_answer": "A.", "model": "m1-x"}
body = calls[-1][1]
assert body["output_config"]["format"]["schema"]["required"] == ["question", "reference_answer"]
assert body["thinking"] == {"type": "adaptive"} and body["model"] == "m1" and "fresh practice items" in body["system"]

grader._post = fake_post([Resp(200, {"stop_reason": "end_turn", "content": [{"type": "text", "text": '{"question":"Q","reference_answer":""}'}]})])
g = grader.generate(cfg, dict(profile, generation_model="cheap"), fields)
assert calls[-1][1]["model"] == "cheap" and g["model"] == "cheap", g

for resp, expect in [
    (Resp(200, {"stop_reason": "end_turn", "content": [{"type": "text", "text": '{"question":"  ","reference_answer":"x"}'}]}), "empty question"),
    (Resp(200, {"stop_reason": "refusal", "content": []}), "write a question"),
]:
    grader._post = fake_post([resp])
    try:
        grader.generate(cfg, profile, fields); raise SystemExit("expected error")
    except grader.GraderError as e:
        assert expect in str(e), e

grader._post = fake_post([Resp(200, {"model": "m1", "stop_reason": "end_turn", "content": [{"type": "text", "text": json.dumps(grading_json)}]})])
r = grader.grade(cfg, profile, fields, "ATT", None, {"question": "GQ", "reference_answer": "GA"})
assert r["verdict"] == "correct" and r["model"] == "m1"
body = calls[-1][1]
assert body["output_config"]["format"]["schema"] == grader.GRADING_SCHEMA
assert "Question shown: GQ" in body["messages"][0]["content"] and "How to fill" in body["system"]
assert grader.build_anthropic_request_body(cfg, profile, fields, "ATT")["messages"][0]["content"] == plain

ocfg = {"provider": "openai_compatible", "api_key": "", "model": "llama", "openai_base_url": "http://x/v1"}
grader._post = fake_post([
    Resp(400, {"error": {"message": "response_format json_schema not supported"}}),
    Resp(200, {"model": "llama", "choices": [{"message": {"content": "```json\n{\"question\": \"Q2\", \"reference_answer\": \"A2\"}\n```"}}]}),
])
g = grader.generate(ocfg, profile, fields)
assert g["question"] == "Q2" and g["reference_answer"] == "A2", g
assert calls[-2][1]["response_format"]["json_schema"]["name"] == "question"
assert calls[-1][1]["response_format"] == {"type": "json_object"}
assert '"question"' in calls[-1][1]["messages"][0]["content"]

grader._post = fake_post([
    Resp(400, {"error": {"message": "Use max_completion_tokens instead"}}),
    Resp(200, {"model": "gpt", "choices": [{"message": {"content": json.dumps(grading_json)}}]}),
])
r = grader.grade(ocfg, profile, fields, "ATT")
assert r["score"] == 97 and r["model"] == "gpt" and "max_completion_tokens" in calls[-1][1]
assert calls[-2][1]["response_format"]["json_schema"]["name"] == "grading"

grader._post = fake_post([Resp(200, {"stop_reason": "end_turn", "content": [{"type": "text", "text": "Because."}]})])
a = grader.follow_up(cfg, profile, fields, "ATT", grading_json, "why?", {"question": "GQ", "reference_answer": "GA"})
assert a == "Because." and "Question shown: GQ" in calls[-1][1]["messages"][0]["content"]
print("test_grader: all passed")

# transient flag: network/429/5xx retryable, auth errors not
import requests as _rq
def _raise(exc):
    def f(*a, **k): raise exc
    return f
grader.requests.post = _raise(_rq.exceptions.Timeout())
del grader._post
import importlib; importlib.reload(grader)
grader.requests.post = _raise(_rq.exceptions.Timeout())
try: grader.generate(cfg, profile, fields); raise SystemExit("expected error")
except grader.GraderError as e: assert e.transient and "timed out" in str(e)
for status, transient in [(429, True), (503, True), (401, False), (400, False)]:
    grader._post = fake_post([Resp(status, {"error": {"message": "x"}})])
    try: grader.generate(cfg, profile, fields); raise SystemExit("expected error")
    except grader.GraderError as e: assert e.transient is transient, (status, e.transient)
print("test_grader: transient errors passed")
