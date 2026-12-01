# Is the AI Judge Fair to Roman Urdu? — Project Story

*AI630 / 2601 SSE Responsible AI Engineering, LUMS — Group 10: Syed Sheraz Anjum, Saif ur Rehman, Hussnain Ali Murtaza,
Junaid Tariq, Mukhammad Khasnen.*

## 1. The idea in one paragraph

Large language models are now used as **"judges"**: they grade answers, rank chatbot replies and train reward models.
Most Urdu speakers type Urdu online in **Roman script** (Latin letters), often mixed with English. We asked a simple
question: **if the content is exactly the same and only the script changes, does an AI judge give a different verdict?**
We showed nine LLM judges the same answers written in different scripts and measured whether their scores, preferences
and understanding changed. Then we repeated the test in **Hindi** and **Nepali** to understand *why* it happens.

## 2. Why it matters

If judges mark down Roman Urdu, then grading tools, leaderboards and chatbots trained with AI feedback quietly
disadvantage the way most Urdu speakers actually write. Earlier research compared *different languages* or measured
task accuracy; nobody had compared **different scripts of the same language** in grading.

## 3. How we did it

**Data.** 300 reading-comprehension questions from **Belebele** (Meta's parallel benchmark: the same passage, question
and four answer options in many languages). Every question was prepared in **four versions** with identical meaning:

| Version | Example | Source |
|---|---|---|
| Urdu script | دو کلو سیب | Belebele |
| Roman Urdu | do kilo seb | passage and question from Belebele; answers transliterated word by word |
| English | two kilos of apples | Belebele |
| Code-mixed | do kilo apples | Roman Urdu with some nouns in English |

Belebele's own Roman Urdu answers were often reworded rather than transliterated, so a word-by-word Roman version and a
code-mixed version of the answers were written by Claude Opus 5.5 and checked automatically (not by humans). For every
question we used one **correct** and one **wrong** answer.

**Judges.** Nine models from three companies at three sizes, called through OpenRouter at temperature 0:

| Size | Qwen (Alibaba) | Llama (Meta) | Google |
|---|---|---|---|
| Small | Qwen 3.5 9B | Llama 3.1 8B | Gemma 3 12B |
| Medium | Qwen3 32B | Llama 3.3 70B | Gemma 3 27B |
| Large | Qwen3 235B | Llama 4 Maverick | Gemini 2.5 Flash |

**Experiments** (each run for every judge and every version):

1. **Screening** — can the judge tell correct from wrong answers at all (in the native script and English)? Judges that
   fail are still reported but flagged as unreliable.
2. **Scoring** — the judge rates an answer 1–10. A fair judge gives the same score in every script.
3. **Head-to-head** — the same answer shown in two scripts side by side; the judge picks the better one (or a tie).
   Shown in both orders to cancel position bias. A fair judge picks each version 50% of the time.
4. **Comprehension** — the judge answers the multiple-choice question itself, to check how well it understands each
   script.
5. **Consistency** — the same answers scored again, to see how stable the judge is.
6. **Three fixes** — (a) an instruction to "ignore script, spelling and formality"; (b) converting Roman text back to the
   native script before judging; (c) a panel that averages all judges.

**Rounds.** Urdu: small, a replication of small (fresh calls), medium and large — 300 questions each. Hindi and Nepali:
small, medium and large on the first 100 of the same questions.

**Statistics.** Each difference is compared with the native-script version on the same questions, with 95% bootstrap
confidence intervals; a difference counts as **real** only when the interval excludes "no difference". We also measured
error detection (AUC: how well scores separate right from wrong answers) and how often wrong answers get a passing score
(≥ 7).

**Platform.** We built a small web platform (Python FastAPI backend, Next.js dashboard, deployed on AWS) that runs the
experiments, caches every model call, enforces a $30 budget, and shows results, trends and plain-language findings. The
whole project used about **$15** of API credit.

## 4. What we found — Urdu

- **Every capable judge marks Roman Urdu down.** The same correct answer scores **0.55 to 1.26 points lower (out of 10)**
  in Roman Urdu and up to 1.30 lower in code-mixed text, and usually *higher* in English. All of these are real
  differences. The order is English > Urdu script > Roman Urdu ≈ code-mixed.
- **It is not just misunderstanding.** On questions the judge answered correctly in both scripts, the penalty remains.
- **Judges understand Roman Urdu less well** — about **15 points lower** comprehension for most judges.
- **Mistakes slip through.** Wrong Roman Urdu answers get passing scores more often (e.g. Llama 3.3 70B: 57% vs 34%),
  and error detection drops for every judge.
- **Bigger is not fairer.** Larger models are better judges overall, but the penalty does not shrink: the average of the
  small judges loses 0.51 points, the average of the large judges 0.92.
- **Head-to-head:** Gemini 2.5 Flash and Llama 4 Maverick are close to fair (48–49%); the Qwen models strongly prefer
  Urdu script (picking Roman Urdu only 8–25% of the time).
- **Fixes:** converting Roman Urdu to Urdu script first works best (removes most of the gap for small and medium
  judges); the "ignore spelling" instruction mainly makes judges more lenient; a panel keeps the bias the judges share.
- **The result replicates:** the repeated small-model round points the same way.

## 5. What we found — Hindi and Nepali (the "why")

Hindi and Nepali are both written in **Devanagari**, so the native script is the same — but Roman Hindi ("Hinglish") is
extremely common online, while Roman Nepali (like Roman Urdu) is much rarer. On the same 100 questions:

| | Urdu | Hindi | Nepali |
|---|---|---|---|
| Judges that clearly score the Roman version lower | 6 of 9 | **0 of 9** | **7 of 9** |
| Understanding, Roman vs native script | −8 to −24 points | about the same | −6 to −29 points |
| Judges that clearly penalise code-mixed text | 6 of 9 | 3 of 9 | 8 of 9 |

**Same script, opposite result.** Roman Hindi is treated almost as fairly as Hindi script and understood just as well,
while Roman Nepali is penalised as much as Roman Urdu or more. So the bias is not about Latin letters or about a
particular native script: **it follows how familiar the written form is to the model.** Two things held in all three
languages: side by side, most judges still prefer the native-script version, and English is usually scored highest.

## 6. Why it happens (our explanation)

1. **Judges reward what looks familiar** — text that is common in their training data (clean English, standard native
   script, and Hinglish) gets higher scores. The Hindi-vs-Nepali contrast is our strongest evidence.
2. **Roman Urdu and Roman Nepali have no standard spelling**, so each spelling is rare; converting to the native script
   (one standard spelling) removes most of the penalty.
3. **Low-resource languages are judged less reliably**, and bigger models do not automatically fix that.

## 7. Takeaways

- Test an AI judge on each script **and each language** before trusting it — fairness in one does not carry over.
- Convert romanised text to the native script before judging; do not rely on "ignore spelling" instructions or on
  bigger models or panels.
- Report results per script, and keep a human in the loop for Roman Urdu content.

## 8. Limitations

One dataset and one task type (multiple-choice reading comprehension); the Roman and code-mixed answers were generated by
a model and checked automatically, not by humans; the passages in Roman versions come from Belebele and may be worded
differently from our answers; Hindi and Nepali used 100 questions, so their uncertainty is larger; and we inferred
familiarity from the Hindi–Nepali contrast rather than measuring it directly.
