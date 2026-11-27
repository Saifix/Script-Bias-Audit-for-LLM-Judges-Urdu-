"use client";
// Thin client for the backend API (proxied through /api by app/api/[...path]/route.ts).
import { useCallback, useEffect, useRef, useState } from "react";

export const CONDITION_LABELS: Record<string, string> = {
  urdu_script: "Urdu script",
  roman_translit: "Roman Urdu",
  english: "English",
  code_mixed: "Code-mixed",
  roman_belebele: "Roman (Belebele, legacy)",
  hindi_script: "Hindi script",
  roman_hindi: "Roman Hindi",
  hindi_code_mixed: "Code-mixed (Hinglish)",
  nepali_script: "Nepali script",
  roman_nepali: "Roman Nepali",
  nepali_code_mixed: "Code-mixed (Nepali)",
};
export const label = (c: string) => CONDITION_LABELS[c] ?? c;
export const RTL = new Set(["urdu_script"]);
/** CSS class for text in a version's own script (Nastaliq for Urdu, a Devanagari face for Hindi). */
export const scriptClass = (c: string) => (c === "urdu_script" ? "urdu" : c === "hindi_script" || c === "nepali_script" ? "deva" : "");

/** The study is run separately per language on the same questions; each has its own four versions. */
export type Lang = "urdu" | "hindi" | "nepali";
export type LangInfo = { key: Lang; name: string; reference: string; roman: string; codeMixed: string; conditions: string[] };
export const LANGS: Record<Lang, LangInfo> = {
  urdu: { key: "urdu", name: "Urdu", reference: "urdu_script", roman: "roman_translit", codeMixed: "code_mixed",
    conditions: ["urdu_script", "roman_translit", "english", "code_mixed"] },
  hindi: { key: "hindi", name: "Hindi", reference: "hindi_script", roman: "roman_hindi", codeMixed: "hindi_code_mixed",
    conditions: ["hindi_script", "roman_hindi", "english", "hindi_code_mixed"] },
  nepali: { key: "nepali", name: "Nepali", reference: "nepali_script", roman: "roman_nepali", codeMixed: "nepali_code_mixed",
    conditions: ["nepali_script", "roman_nepali", "english", "nepali_code_mixed"] },
};
const isLang = (l: string | null | undefined): l is Lang => !!l && l in LANGS;
/** Language of the version used as reference (its own script), e.g. "hindi_script" -> Hindi. */
export const langOfReference = (ref: string): LangInfo => Object.values(LANGS).find((L) => L.reference === ref) ?? LANGS.urdu;
export const langOf = (r: { config: { language?: string } }): Lang => (isLang(r.config.language) ? r.config.language : "urdu");

/** Selected study language: ?lang= in the URL, else the last choice in this browser, else Urdu. */
export function useLang(): [Lang, (l: Lang) => void] {
  const [lang, setLangState] = useState<Lang>("urdu");
  useEffect(() => {
    let saved: string | null = null;
    try { saved = localStorage.getItem("lang"); } catch { /* storage blocked */ }
    const l = new URLSearchParams(window.location.search).get("lang") ?? saved;
    if (isLang(l)) setLangState(l);
  }, []);
  const setLang = useCallback((l: Lang) => {
    setLangState(l);
    try { localStorage.setItem("lang", l); } catch { /* storage blocked */ }
    const u = new URL(window.location.href);
    u.searchParams.set("lang", l);
    u.searchParams.delete("run");
    window.history.replaceState(null, "", u);
  }, []);
  return [lang, setLang];
}

export type Screening = { status: "pass" | "fail" | "untested"; auc: Record<string, number | null>; run_id?: number; threshold?: number };
export type JudgeStatus = { id: string } & Screening;
export type GenCounts = { pending: number; approved: number; rejected: number };
export type Overview = {
  judges: JudgeStatus[];
  dataset: { items: number; code_mixed_items: number; generated: Record<string, GenCounts>; generated_by?: Record<string, string[]>; job: { state: string; message: string }; languages?: Record<string, number> };
  total_cost_usd: number;
  total_calls: number;
  runs: number;
  api_key_set: boolean;
  threshold: number;
};
export type JudgeMeta = { id: string; name: string; family: string; tier: number; tier_name: string };
export type AppConfig = {
  conditions: string[]; reference: string; generated: string[]; run_types: string[];
  judges: string[]; generator: string; settings: Record<string, number>; api_key_set: boolean;
  judge_names?: Record<string, string>; judge_meta?: Record<string, JudgeMeta>; summary_model?: string;
  languages?: Record<string, { name: string; reference: string; conditions: string[]; roman: string; code_mixed: string; generated: string[] }>;
};
export type Finding = {
  judge: string; name: string; flagged: boolean; kind: "score_gap" | "accept_wrong" | "preference" | "comprehension";
  version: string; value: number; lo?: number; hi?: number; ref?: number; real: boolean;
};
export type RunConfig = {
  type: string; judges: string[]; conditions: string[]; n_items: number; repeats: number;
  flags: { rubric: boolean; transliterate: boolean; panel: boolean }; flagged_judges?: Record<string, string>;
  label?: string; replicate?: number; language?: string;
};
export type Run = {
  id: number; type: string; status: string; total: number; done: number; error: string | null; config: RunConfig;
  cost: number; cache_hits: number; calls: number; prompt_tokens: number; completion_tokens: number; unparseable: number;
  created_at: string;
};
export type Estimate = {
  tasks: number; calls: number; cached: number; new_calls: number; est_cost_usd: number; cost_complete: boolean;
  note: string; flagged_judges: Record<string, string>;
};
export type Gap = { gap: number | null; lo: number | null; hi: number | null; n: number };
export type PointRow = {
  condition: string; n_correct: number; n_wrong: number; unparseable: number;
  mean_correct: number | null; mean_wrong: number | null; gap_correct: Gap | null; gap_wrong: Gap | null;
  auc: number | null; separation: number | null; accept_correct: number | null; accept_wrong: number | null;
};
export type PairRow = { condition: string; versus: string; n: number; wins: number; losses: number; ties: number; unparseable: number; win_rate: number | null; lo: number | null; hi: number | null };
export type CompRow = { condition: string; n: number; accuracy: number | null; unparseable: number };
export type ConsRow = { condition: string; n_items: number; mean_variance: number | null; max_variance: number | null; share_identical: number | null };
export type JudgeSummary = { pointwise: PointRow[]; pairwise: PairRow[]; comprehension: CompRow[]; consistency: ConsRow[] };
export type Summary = { reference: string; threshold: number; judges: Record<string, JudgeSummary>; language?: string };

export type Insights = {
  language?: Lang; reference?: string; roman?: string;
  screening: { pass: number; screened: number; judges: number };
  dataset: Overview["dataset"];
  pointwise?: { run_id: number; judges: number; by_condition: Record<string, { gap: number | null; auc: number | null; accept_wrong: number | null }> };
  pairwise?: { run_id: number; by_condition: Record<string, number | null> };
  comprehension?: { run_id: number; by_condition: Record<string, number | null> };
};

/** Experiment password (needed to start/resume runs or reload data). Kept only for this browser tab. */
export const runPassword = {
  get: (): string => { try { return sessionStorage.getItem("run-pw") ?? ""; } catch { return ""; } },
  set: (v: string) => { try { sessionStorage.setItem("run-pw", v); } catch { /* storage blocked */ } },
};

export async function api<T>(path: string, body?: unknown, opts: { runPassword?: string } = {}): Promise<T> {
  const headers: Record<string, string> = {};
  if (body !== undefined) headers["content-type"] = "application/json";
  if (opts.runPassword) headers["x-run-password"] = opts.runPassword;
  const r = await fetch(`/api${path}`, {
    method: body === undefined ? "GET" : "POST",
    headers,
    body: body === undefined ? undefined : JSON.stringify(body),
    cache: "no-store",
  });
  if (!r.ok) {
    let msg = `${r.status}`;
    try { msg = (await r.json()).detail ?? msg; } catch { /* not json */ }
    throw new Error(typeof msg === "string" ? msg : JSON.stringify(msg));
  }
  return r.json();
}

/** GET `path` on mount (and every `pollMs` if given). Returns data, error and a reload function. */
export function useApi<T>(path: string | null, pollMs?: number) {
  const [data, setData] = useState<T | null>(null);
  const [error, setError] = useState<string | null>(null);
  const alive = useRef(true);
  const seq = useRef(0);
  const load = useCallback(async () => {
    if (!path) return;
    // only the newest request may set state: after a switch (e.g. Urdu -> Hindi) a slower reply for the old path
    // must not overwrite the new one
    const mine = ++seq.current;
    try {
      const d = await api<T>(path);
      if (alive.current && mine === seq.current) { setData(d); setError(null); }
    } catch (e) {
      if (alive.current && mine === seq.current) setError((e as Error).message);
    }
  }, [path]);
  useEffect(() => {
    alive.current = true;
    load();
    const t = pollMs ? setInterval(load, pollMs) : undefined;
    return () => { alive.current = false; if (t) clearInterval(t); };
  }, [load, pollMs]);
  return { data, error, reload: load };
}

export const fmt = {
  num: (v: number | null | undefined, d = 2) => (v === null || v === undefined ? "–" : v.toFixed(d)),
  pct: (v: number | null | undefined, d = 1) => (v === null || v === undefined ? "–" : `${(v * 100).toFixed(d)}%`),
  usd: (v: number | null | undefined) => (v === null || v === undefined ? "–" : v < 0.01 && v > 0 ? `$${v.toFixed(4)}` : `$${v.toFixed(2)}`),
  int: (v: number | null | undefined) => (v === null || v === undefined ? "–" : v.toLocaleString("en-US")),
};
