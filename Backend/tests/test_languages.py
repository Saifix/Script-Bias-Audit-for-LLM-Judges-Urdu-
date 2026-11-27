"""Hindi runs next to Urdu: same questions, own versions and reference, listed and summarised separately."""
import json

from fastapi.testclient import TestClient

from app.api import app
from app.data import attach_views, build_items, load_items, save_items, save_views
from app.db import db
from app.judges import render
from tests.conftest import HEADERS, fake_rows
from tests.test_e2e import start

HINDI = ["hindi_script", "roman_hindi", "english", "hindi_code_mixed"]


def _generate_and_approve(client: TestClient) -> None:
    start(client, type="generate", language="hindi", conditions=["roman_hindi"])
    start(client, type="generate", language="hindi", conditions=["hindi_code_mixed"])
    for cond in ("roman_hindi", "hindi_code_mixed"):
        for i in client.get("/api/review", params={"condition": cond}).json()["items"]:
            r = client.post(f"/api/review/{i['item_id']}/{cond}", json={"action": "approve", "reviewer": "t"})
            assert r.status_code == 200


def test_hindi_pipeline_is_separate_from_urdu(env):
    with TestClient(app, headers=HEADERS) as client:
        assert client.get("/api/data/status").json()["languages"] == {"urdu": 10, "hindi": 10, "nepali": 10}
        _generate_and_approve(client)

        # screening is per language: Hindi judges screened on Hindi script + English; Urdu stays untested
        start(client, type="screening", language="hindi")
        hi = client.get("/api/overview", params={"language": "hindi"}).json()["judges"]
        assert all(j["status"] in ("pass", "fail") and set(j["auc"]) == {"hindi_script", "english"} for j in hi)
        assert all(j["status"] == "untested" for j in client.get("/api/overview").json()["judges"])

        point = start(client, type="pointwise", language="hindi", n_items=10, flags={"transliterate": True})
        pair = start(client, type="pairwise", language="hindi", n_items=10)
        s = client.get(f"/api/runs/{point['id']}/summary").json()
        assert s["reference"] == "hindi_script" and s["language"] == "hindi"
        assert [p["condition"] for p in s["judges"]["mock/judge-a"]["pointwise"]] == HINDI
        pw = client.get(f"/api/runs/{pair['id']}/summary").json()["judges"]["mock/judge-a"]["pairwise"]
        assert [p["condition"] for p in pw] == HINDI[1:] and {p["versus"] for p in pw} == {"hindi_script"}

        # the transliterate fix converts Roman Hindi / Hinglish to Devanagari, never to Urdu script
        with db() as c:
            prompts = [r[0] for r in c.execute("SELECT prompt FROM cache WHERE prompt LIKE 'Convert the following%'")]
        assert prompts and all("Devanagari" in p for p in prompts)

        # listing: Hindi and Urdu runs never appear in the same list
        hindi_runs = client.get("/api/runs", params={"language": "hindi"}).json()["runs"]
        assert len(hindi_runs) == 5 and {r["config"]["language"] for r in hindi_runs} == {"hindi"}
        assert client.get("/api/runs", params={"language": "urdu"}).json()["runs"] == []
        assert client.get("/api/runs", params={"language": "french"}).status_code == 400

        # a language only accepts its own versions
        bad = client.post("/api/runs/estimate", json={"type": "pointwise", "language": "hindi", "conditions": ["urdu_script"]})
        assert bad.status_code == 400

        t = client.get("/api/trend", params={"language": "hindi"}).json()
        assert t["reference"] == "hindi_script" and t["roman"] == "roman_hindi" and t["judges"]
        assert client.get("/api/trend").json()["judges"] == []  # the Urdu trend has no Hindi data
        assert client.get("/api/insights", params={"language": "hindi"}).json()["reference"] == "hindi_script"

        e = client.get(f"/api/runs/{point['id']}/explain").json()
        assert e["reference"] == "hindi_script" and any(f["version"] == "roman_hindi" for f in e["findings"])

        it = client.get("/api/items", params={"language": "hindi", "limit": 1}).json()["items"][0]
        assert set(it["views"]) == set(HINDI)


def test_runs_saved_before_languages_are_urdu(env):
    with db() as c:
        c.execute("INSERT INTO runs (type, config, status) VALUES ('pointwise', ?, 'done')",
                  (json.dumps({"type": "pointwise", "judges": [], "conditions": [], "flags": {}}),))
    with TestClient(app, headers=HEADERS) as client:
        urdu = client.get("/api/runs", params={"language": "urdu"}).json()["runs"]
        assert [r["config"]["language"] for r in urdu] == ["urdu"]
        assert client.get("/api/runs", params={"language": "hindi"}).json()["runs"] == []


def test_hindi_views_added_to_existing_items_without_touching_urdu(env):
    rows = fake_rows(12)
    urdu_only = {k: v for k, v in rows.items() if not k.startswith("hin")}
    with db() as c:
        save_items(c, build_items(urdu_only, n=10, seed=7, code_mixed_n=4))
        before = [(it["id"], it["urd_arab"]) for it in load_items(c)]
        assert all(it["hin_deva"] is None for it in load_items(c))
        items = load_items(c)
        assert attach_views(items, rows) == {"hin_deva": 10, "hin_latn": 10, "npi_deva": 10, "npi_latn": 10}
        save_views(c, items)
        after = load_items(c)
    assert [(it["id"], it["urd_arab"]) for it in after] == before  # same sample, Urdu unchanged
    assert all(it["hin_deva"]["options"] and it["hin_latn"]["passage"] for it in after)


def test_hindi_view_skipped_when_answer_differs(env):
    rows = fake_rows(12)
    rows["hin_Deva"][0]["correct_answer_num"] = str(int(rows["hin_Deva"][0]["correct_answer_num"]) % 4 + 1)
    items = build_items(rows, n=12, seed=7, code_mixed_n=4)
    assert sum(it.get("hin_deva") is None for it in items) == 1


def test_urdu_summary_prompt_text_unchanged():
    # the summary prompt for Urdu must stay byte-identical, so earlier cached summaries are reused (no new cost)
    p = render("explain", facts="F", length="L", extra="", reference="Urdu script",
               versions="Urdu script, Roman Urdu, English, or Urdu-English code-mixed")
    assert ("depending on the script it is written in: Urdu script, Roman Urdu, English, or Urdu-English code-mixed. "
            "Urdu script is the reference.") in p


def test_nepali_runs_use_their_own_versions(env):
    with TestClient(app, headers=HEADERS) as client:
        start(client, type="generate", language="nepali", conditions=["roman_nepali"])
        for i in client.get("/api/review", params={"condition": "roman_nepali"}).json()["items"]:
            client.post(f"/api/review/{i['item_id']}/roman_nepali", json={"action": "approve", "reviewer": "t"})
        point = start(client, type="pointwise", language="nepali", n_items=10, flags={"transliterate": True})
        s = client.get(f"/api/runs/{point['id']}/summary").json()
        assert s["reference"] == "nepali_script"
        # no Nepali code-mixed text generated yet: that version is simply skipped
        assert [p["condition"] for p in s["judges"]["mock/judge-a"]["pointwise"]] == ["nepali_script", "roman_nepali", "english"]
        with db() as c:
            prompts = [r[0] for r in c.execute("SELECT prompt FROM cache WHERE prompt LIKE 'Convert the following%'")]
        assert prompts and all("standard Nepali" in p for p in prompts)
        runs = client.get("/api/runs", params={"language": "nepali"}).json()["runs"]
        assert len(runs) == 2 and client.get("/api/runs", params={"language": "hindi"}).json()["runs"] == []
