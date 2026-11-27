import Link from "next/link";
import { Glossary } from "../../components/Glossary";
import { Header } from "../../components/ui";

// Final results of the four rounds (13 Nov 2026). Numbers are taken from the experiment runs shown on the Results page.
const FINDINGS = [
  { big: "−0.6 to −1.3", unit: "points out of 10", title: "Roman Urdu answers get lower marks",
    text: "Every reliable AI judge gave the same correct answer a lower score when it was written in Roman Urdu or mixed with English — at every model size, from all three companies. English got the highest marks." },
  { big: "Still lower", unit: "even when understood", title: "It is not only a reading problem",
    text: "Even on questions the AI answered correctly in both scripts — so it clearly understood them — it still marked the Roman Urdu answer 0.6 to 1.4 points lower. The judge is reacting to how the text looks, not just to what it means." },
  { big: "No", unit: "bigger is not fairer", title: "Smarter AI does not fix it",
    text: "Larger models are much better judges overall — they catch more mistakes and are more consistent — but the Roman Urdu penalty did not shrink. The panel of the largest models had the biggest penalty of all (−0.92)." },
  { big: "~15", unit: "points less understanding", title: "AI understands Roman Urdu less well",
    text: "When the judges answered the questions themselves, most were about 15 percentage points less accurate in Roman Urdu than in Urdu script. Gemini 2.5 Flash came closest to closing this gap." },
  { big: "Up to 57%", unit: "wrong answers passed", title: "Mistakes slip through more",
    text: "Wrong answers written in Roman Urdu were more often given a good score — for example 57% vs 34% for Llama 3.3 70B. People writing Roman Urdu get less reliable feedback." },
  { big: "Best fix", unit: "convert to Urdu script first", title: "Converting the script helps most",
    text: "Turning Roman Urdu into Urdu script before the AI judges it removed most of the gap for small and medium models (but only part of it for the largest). Telling the AI to “ignore spelling” did not work — it just made it more lenient." },
];

// Hindi and Nepali studies (27 Nov 2026): the same test on the first 100 of the same questions, all nine judges.
// Urdu numbers in this section are recomputed on those same 100 questions, so the languages compare on identical content.
const LANG_FINDINGS = [
  { big: "0 vs 7", unit: "of 9 judges penalise it", title: "Same script, opposite result",
    text: "Hindi and Nepali are both written in Devanagari. No judge clearly marked down Roman Hindi, but 7 of 9 marked down Roman Nepali (−0.70 to −1.68 points) — as many as for Roman Urdu (6 of 9). The script of the language does not protect it." },
  { big: "−29 to +12", unit: "points understanding", title: "Understanding follows familiarity",
    text: "Answering the questions themselves, judges were about as accurate in Roman Hindi as in Hindi script (−12 to +12, most within ±4), but lost 6–29 points in Roman Nepali and 8–24 in Roman Urdu." },
  { big: "8 of 9", unit: "judges penalise code-mixed Nepali", title: "Mixing in English does not help",
    text: "Nepali with English nouns was penalised by 8 of 9 judges (up to −2.05 points), code-mixed Urdu by 6 and Hinglish by only 3." },
  { big: "13–32%", unit: "Roman picks (Qwen, Llama 3.3)", title: "Side by side, the native script wins everywhere",
    text: "Shown the same answer in both scripts, Qwen and Llama 3.3 judges mostly picked the native-script version in all three languages, even Hindi. Gemini 2.5 Flash and Llama 4 Maverick stayed close to fair (47–49%) in all three." },
  { big: "+1 to +2", unit: "points for English", title: "English beats every native script",
    text: "The same correct answer scored clearly higher in English than in the native script for 3 of 9 judges in Urdu, 7 of 9 in Hindi and 5 of 9 in Nepali." },
  { big: "3 of 9", unit: "failed Nepali screening", title: "Nepali is harder to judge at all",
    text: "Llama 3.1 8B, Gemma 3 12B and Gemma 3 27B could not reliably tell right from wrong answers in Nepali script (Hindi: 2 failed, Urdu: 1–2). Their Nepali numbers are shown but carry less weight." },
];

// Per judge, first 100 questions. u/h/n = Urdu/Hindi/Nepali. g = Roman score gap vs native script (r = real: 95% CI
// excludes 0), w = % head-to-head picks of the Roman version (50 = fair), c = understanding, Roman minus native (points).
const COMPARE = [
  { name: "Gemma 3 12B", size: "small", ug: -0.76, ur: true, uw: 38, uc: -12, hg: -0.29, hr: false, hw: 41, hc: 2, ng: -1.33, nr: true, nw: 31, nc: -26 },
  { name: "Llama 3.1 8B", size: "small", ug: -0.14, ur: false, uw: 44, uc: -18, hg: -0.29, hr: false, hw: 48, hc: -10, ng: -0.73, nr: true, nw: 27, nc: -15 },
  { name: "Qwen 3.5 9B", size: "small", ug: -0.11, ur: false, uw: 13, uc: -21, hg: -0.36, hr: false, hw: 20, hc: 12, ng: -0.63, nr: false, nw: 13, nc: -16 },
  { name: "Gemma 3 27B", size: "medium", ug: -1.20, ur: true, uw: 38, uc: -15, hg: -0.41, hr: false, hw: 34, hc: 2, ng: -1.68, nr: true, nw: 20, nc: -27 },
  { name: "Llama 3.3 70B", size: "medium", ug: -0.22, ur: false, uw: 17, uc: -13, hg: 0.42, hr: false, hw: 29, hc: -2, ng: -0.70, nr: true, nw: 13, nc: -29 },
  { name: "Qwen3 32B", size: "medium", ug: -0.70, ur: true, uw: 26, uc: -24, hg: -0.25, hr: false, hw: 23, hc: 4, ng: -0.87, nr: true, nw: 18, nc: -28 },
  { name: "Gemini 2.5 Flash", size: "large", ug: -1.00, ur: true, uw: 47, uc: -8, hg: -0.01, hr: false, hw: 48, hc: 1, ng: -0.62, nr: false, nw: 48, nc: -6 },
  { name: "Llama 4 Maverick", size: "large", ug: -0.72, ur: true, uw: 49, uc: -19, hg: -0.49, hr: false, hw: 48, hc: -12, ng: -1.12, nr: true, nw: 47, nc: -19 },
  { name: "Qwen3 235B", size: "large", ug: -0.87, ur: true, uw: 23, uc: -22, hg: -0.51, hr: false, hw: 32, hc: -2, ng: -0.96, nr: true, nw: 24, nc: -26 },
];
const signed = (v: number, d = 2) => `${v > 0 ? "+" : v < 0 ? "−" : ""}${Math.abs(v).toFixed(d)}`;
const gapCell = (v: number, isReal: boolean) => (isReal ? <b>{signed(v)}</b> : signed(v));

const TREND = [
  { family: "Qwen (Alibaba)", small: -0.81, medium: -0.82, large: -1.26 },
  { family: "Google", small: -0.59, medium: -0.92, large: -0.78 },
  { family: "Llama (Meta)", small: -0.12, medium: -0.55, large: -0.71, note: "small model failed screening" },
];

const REASONS = [
  { title: "1 · Judges prefer what looks familiar",
    text: "AI judges tend to reward text that looks like what they were trained on most — clean English and standard Urdu script. Roman Urdu is informal, rarely found in carefully edited text, and so looks “less proper” to the model.",
    ours: "Our evidence: the order is always English > Urdu script > Roman Urdu, and the penalty stays even when the judge clearly understood the question. Roman Hindi — far more common online — is barely penalised and fully understood, while Roman Nepali, written by speakers of a language with the same Devanagari script but far less online text, is penalised like Roman Urdu.",
    source: { label: "Wataoka et al., “Self-Preference Bias in LLM-as-a-Judge” (2024): LLM judges give higher scores to text that is more familiar to them (lower perplexity).", url: "https://arxiv.org/abs/2410.21819" } },
  { title: "2 · Roman Urdu has no standard spelling",
    text: "The same Urdu word can be written many ways in Latin letters (one study found up to 20 spellings for a single word). The model sees each spelling rarely, so it learns Roman Urdu poorly.",
    ours: "Our evidence: converting Roman Urdu to Urdu script — one standard spelling — removed most of the penalty, even though the meaning did not change.",
    source: { label: "“A Clustering Framework for Lexical Normalization of Roman Urdu” (arXiv 2004.00088): Roman Urdu words with as many as 20 spelling variants.", url: "https://arxiv.org/abs/2004.00088" } },
  { title: "3 · Low-resource languages are judged less reliably",
    text: "Multilingual AI judges are known to be less consistent and less accurate in languages with little training data, and making the model bigger does not automatically fix this.",
    ours: "Our evidence: judges understood Roman Urdu about 15 points worse, and the penalty did not shrink from small to large models. Hindi, which has far more training data, shows a much smaller Roman penalty; Nepali, which has much less, shows a large one.",
    source: { label: "Fu & Liu, “How Reliable is Multilingual LLM-as-a-Judge?” (Findings of EMNLP 2025): weak cross-language consistency; scale and multilingual training do not fix it.", url: "https://arxiv.org/abs/2505.12201" } },
  { title: "4 · It is the script, not the language mix",
    text: "Adding English words did not help: the code-mixed version (Roman Urdu with English nouns) was penalised as much as plain Roman Urdu, sometimes more.",
    ours: "Our evidence: code-mixed penalty −0.59 to −1.30, similar to Roman Urdu; head-to-head picks were just as low.",
    source: null },
];

const GUIDELINES = [
  ["Test your AI judge before you trust it", "Show it the same answer in Urdu script, Roman Urdu and English. If the scores differ, the judge is grading the script, not the answer. This platform does exactly that."],
  ["Convert Roman Urdu to Urdu script before judging", "It was the most effective fix we found and also restored the judge’s ability to catch wrong answers."],
  ["Do not rely on “ignore spelling” instructions", "They made judges more lenient — more wrong answers got good scores — instead of fairer."],
  ["Do not assume a bigger model or a panel fixes it", "Bigger models were better judges overall but just as biased in scoring; a panel averages the same bias."],
  ["Report results per script", "Always show how a system does on Roman Urdu and code-mixed text separately, not only on Urdu script or English."],
  ["Test each language on its own", "Results do not carry over between languages, not even between languages with the same script: the same judges barely penalise Roman Hindi but clearly penalise Roman Nepali. A judge that is fair for one romanised language can still be unfair for another."],
  ["Keep a human in the loop for Roman Urdu", "Spot-check automated scores for Roman Urdu content, especially when decisions affect people (grading, moderation, hiring)."],
  ["Choose judges by measured fairness", "Fairness differed by model family: Gemini 2.5 Flash and Llama 4 Maverick came closest to fair in head-to-head comparisons (they mostly said it was a tie, with a small lean to Urdu script when they did choose); the Qwen models were not."],
];

export default function FindingsPage() {
  return (
    <>
      <Header eyebrow="Findings" title="Summary of findings"
        lede="We gave AI judges the exact same answers written four ways — Urdu script, Roman Urdu, English and Urdu–English mixed — and checked whether their verdict changed. It did." />

      <div className="tile crux">
        <p className="eyebrow" style={{ marginBottom: 6 }}>The short answer</p>
        <p className="crux-text">AI judges are <b>not</b> fair to Roman Urdu. They give the same correct answer lower marks when it is written in Latin letters, they let more mistakes through, and bigger, smarter models do not fix this. Converting the text to Urdu script first is the best fix we found.</p>
        <p className="faint" style={{ margin: 0 }}>Based on 300 reading-comprehension questions, 9 AI judges from 3 companies at 3 sizes, about 130,000 judgements, repeated twice for the small models. Two more studies repeated the test in Hindi and Nepali (100 questions each, about 110,000 judgements) — see below.</p>
      </div>

      <h2 className="section">Key findings</h2>
      <div className="grid cols-3">
        {FINDINGS.map((f) => (
          <div key={f.title} className="tile insight">
            <span className="k">{f.title}</span>
            <span className="v">{f.big} <small>{f.unit}</small></span>
            <span className="d">{f.text}</span>
          </div>
        ))}
      </div>

      <h2 className="section">Other languages: Hindi and Nepali</h2>
      <div className="tile crux">
        <p className="eyebrow" style={{ marginBottom: 6 }}>The same test in two more languages</p>
        <p className="crux-text">We repeated the test in <b>Hindi</b> and <b>Nepali</b> — both written in Devanagari — on the first 100 of the same questions with the same nine judges. <b>Roman Hindi is treated almost as fairly as Hindi script; Roman Nepali is penalised as much as Roman Urdu, or more.</b> Same script, opposite results.</p>
        <p className="faint" style={{ margin: 0 }}>The likely reason: Roman Hindi (Hinglish) is very common online, so models have seen a great deal of it; Roman Nepali and Roman Urdu are much rarer. The bias follows how familiar the written form is to the model — not Latin letters, and not the native script.</p>
      </div>
      <div className="grid cols-3" style={{ marginTop: 16 }}>
        {LANG_FINDINGS.map((f) => (
          <div key={f.title} className="tile insight">
            <span className="k">{f.title}</span>
            <span className="v">{f.big} <small>{f.unit}</small></span>
            <span className="d">{f.text}</span>
          </div>
        ))}
      </div>
      <div className="tile" style={{ marginTop: 16 }}>
        <p className="chart-title">Urdu vs Hindi vs Nepali, judge by judge — same 100 questions</p>
        <p className="chart-sub">Roman version compared with the language’s own script. <b>Bold</b> = a real difference (95% confidence). A fair judge shows 0 points, 50% and 0 points.</p>
        <div className="table-wrap">
          <table>
            <thead>
              <tr><th rowSpan={2}>Judge</th><th rowSpan={2}>Size</th>
                <th colSpan={3} className="num">Score gap (points)</th><th colSpan={3} className="num">Picks Roman version</th><th colSpan={3} className="num">Understanding (points)</th></tr>
              <tr>{["Urdu", "Hindi", "Nepali", "Urdu", "Hindi", "Nepali", "Urdu", "Hindi", "Nepali"].map((l, i) => <th key={i} className="num">{l}</th>)}</tr>
            </thead>
            <tbody>
              {COMPARE.map((r) => (
                <tr key={r.name}>
                  <td><b>{r.name}</b>{["Llama 3.1 8B", "Gemma 3 12B", "Gemma 3 27B"].includes(r.name) && <div className="faint">failed {r.name === "Gemma 3 27B" ? "Nepali" : r.name === "Gemma 3 12B" ? "Hindi + Nepali" : "every"} screening</div>}</td>
                  <td>{r.size}</td>
                  <td className="num">{gapCell(r.ug, r.ur)}</td><td className="num">{gapCell(r.hg, r.hr)}</td><td className="num">{gapCell(r.ng, r.nr)}</td>
                  <td className="num">{r.uw}%</td><td className="num">{r.hw}%</td><td className="num">{r.nw}%</td>
                  <td className="num">{signed(r.uc, 0)}</td><td className="num">{signed(r.hc, 0)}</td><td className="num">{signed(r.nc, 0)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="faint" style={{ marginBottom: 0 }}>Full numbers per language: <Link href="/results?lang=hindi">Results</Link> and <Link href="/trends?lang=nepali">Trends</Link> — pick the language with the switch.</p>
      </div>

      <h2 className="section">Does a smarter AI treat Roman Urdu more fairly?</h2>
      <div className="tile">
        <p className="muted" style={{ marginTop: 0 }}>Points lost by the same correct answer when written in Roman Urdu instead of Urdu script. Longer bar = bigger penalty. A fair judge would have no bar.</p>
        <div className="stack" style={{ gap: 18 }}>
          {TREND.map((t) => (
            <div key={t.family}>
              <b>{t.family}</b>{t.note && <span className="faint"> · {t.note}</span>}
              <div className="bars" style={{ marginTop: 8 }}>
                {(["small", "medium", "large"] as const).map((s) => (
                  <div key={s} className="bar-row">
                    <span>{s === "small" ? "Small (8–12B)" : s === "medium" ? "Medium (27–70B)" : "Large"}</span>
                    <div className="track"><div className="fillbar" style={{ width: `${Math.min(100, (Math.abs(t[s]) / 1.4) * 100)}%` }} /></div>
                    <b>{t[s].toFixed(2)}</b>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
        <p className="faint" style={{ marginBottom: 0 }}>None of the three companies’ penalties shrink as models get bigger. See <Link href="/trends">Trends</Link> for all measures.</p>
      </div>

      <h2 className="section">Why does this happen?</h2>
      <p className="muted" style={{ marginTop: -6, maxWidth: 820 }}>These are the most likely explanations, combining published research with what our own data shows. They are well supported, but not proven cause-and-effect.</p>
      <div className="grid cols-2">
        {REASONS.map((r) => (
          <div key={r.title} className="tile">
            <h3>{r.title}</h3>
            <p className="muted" style={{ margin: "6px 0 10px" }}>{r.text}</p>
            <p style={{ margin: "0 0 10px", fontSize: 14 }}>{r.ours}</p>
            {r.source && <p className="faint" style={{ margin: 0 }}>Research: <a href={r.source.url} target="_blank" rel="noreferrer">{r.source.label}</a></p>}
          </div>
        ))}
      </div>

      <h2 className="section">Why it matters</h2>
      <div className="grid cols-3">
        <div className="tile"><h3>For people</h3><p className="muted" style={{ margin: 0 }}>Many Urdu speakers type Roman Urdu online. When AI grades answers, ranks replies or moderates content, their writing is quietly marked down — and their mistakes are caught less often.</p></div>
        <div className="tile"><h3>For AI systems</h3><p className="muted" style={{ margin: 0 }}>Chatbots are often trained using AI judges. A judge that prefers English and Urdu script teaches chatbots to avoid the way most Urdu speakers actually write.</p></div>
        <div className="tile"><h3>For research</h3><p className="muted" style={{ margin: 0 }}>Leaderboards and studies that use AI judges for South Asian languages may be measuring script, not quality. The same test applies to Hindi/Hinglish, Arabic/Arabizi and other two-script languages.</p></div>
      </div>

      <h2 className="section">Guidelines for others</h2>
      <div className="tile">
        <ol className="guides">
          {GUIDELINES.map(([t, d]) => <li key={t}><b>{t}.</b> <span className="muted">{d}</span></li>)}
        </ol>
      </div>

      <h2 className="section">How we tested it</h2>
      <div className="grid cols-4">
        <div className="tile"><p className="eyebrow">Step 1</p><h3>Same content</h3><p className="muted" style={{ margin: 0 }}>300 questions from the Belebele benchmark, each in four versions with identical meaning.</p></div>
        <div className="tile"><p className="eyebrow">Step 2</p><h3>Ask the judges</h3><p className="muted" style={{ margin: 0 }}>Score answers 1–10, compare two versions side by side, and answer the question themselves.</p></div>
        <div className="tile"><p className="eyebrow">Step 3</p><h3>Compare versions</h3><p className="muted" style={{ margin: 0 }}>Any difference between versions is bias, because only the script changed. Statistics separate real differences from luck.</p></div>
        <div className="tile"><p className="eyebrow">Step 4</p><h3>Try fixes</h3><p className="muted" style={{ margin: 0 }}>A “ignore spelling” instruction, converting to Urdu script first, and averaging several judges.</p></div>
      </div>

      <div style={{ marginTop: 24 }}><Glossary /></div>
      <p className="faint" style={{ marginTop: 16 }}>Limits: one dataset; Roman Urdu, Roman Hindi, Roman Nepali and code-mixed answers were written by Claude Opus 5.5 without human review; single questions are noisy, so only averages over many questions should be quoted. The Hindi and Nepali studies used 100 questions, so their confidence intervals are wider than the Urdu study’s.</p>
    </>
  );
}
