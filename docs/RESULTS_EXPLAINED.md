# Results Explained: The Base Paper's Metrics and Ours

An easy guide to **every metric** in the base paper and in our study, **what each one found**, and **how the two
connect**. Each metric is explained the same way: what it measures, an analogy, a real number, and what that number
means.

Contents:

- Part A: The one analogy used throughout
- Part B: The base paper, its metrics and its results
- Part C: Our study, our metrics and our results
- Part D: Their metrics vs ours, side by side
- Part E: The whole story in 10 sentences

Figures referred to are in `docs/report_figures/`.

---

## Part A: The one analogy used throughout

Think of an **LLM judge as a teacher marking exam papers**.

| Study item | Analogy |
|---|---|
| The LLM judge | the teacher |
| The answer being judged | a student's paper |
| The correct answer (we know it from the dataset) | the answer key, which **we** hold and the teacher does not |
| Language (base paper) | the paper is **translated** into another language |
| Script (our study) | the paper is **rewritten in different handwriting**, with exactly the same words |

**A fair teacher gives the same paper the same mark, whatever language or handwriting it comes in.** Both studies
test whether that is true. The base paper changes the **language**; we change only the **handwriting (script)**.

---

## Part B: The base paper, its metrics and its results

**Fu & Liu, "How Reliable is Multilingual LLM-as-a-Judge?", Findings of EMNLP 2025.**

### B1. What they did

- **Same content in 25 languages:** the same questions and answers, given to the judges in each language.
- **Five tasks:**
  - question answering (XQuAD)
  - maths word problems (MGSM)
  - translation (WMT23)
  - summaries (WikiLingua)
  - dialogue (XDailyDialog)
- **Six judges:** GPT-3.5, GPT-4o, Gemini-2.0-Flash, Llama-3.3-70B, Qwen-2.5-72B and Aya-Expanse-32B. (The paper's
  text says "five", but its tables list six.) Aya is specially trained on many
  languages.
- **Two judging formats:**
  - **Yes/No:** "Is this answer correct?"
  - **Grade 1–5:** "How good is this answer?"
- **The answers judged were the correct (reference) answers.** So a perfect judge would always say "Yes" and always
  give 5.

*Analogy:* one exam, translated into 25 languages, marked by the same five teachers. Every paper is actually correct.
Do the teachers notice that in every language?

### B2. Their metrics, one by one

#### Metric 1: Fleiss' kappa (κ), their main metric

- **What it measures:** do the verdicts stay the same across **all** languages? Each language is treated as a separate
  "rater". If a judge says "Yes" in English but "No" in Telugu for the same item, agreement drops.
- **Why not just count agreement?** Some agreement happens **by luck**. If a judge says "Yes" 90% of the time
  everywhere, two languages will often agree even if the judge is careless. Kappa removes that lucky agreement:

  ```
  κ = (agreement seen − agreement expected by luck) / (1 − agreement expected by luck)
  ```

  1 = always the same verdict; 0 = no better than luck.
- **Analogy:** 25 examiners (one per language) mark the same pile of papers. Fleiss' κ asks how much they agree
  **beyond what you'd get from coin-flipping**.
- **How to read the number** (common scale, Landis & Koch):

  | κ | Meaning |
  |---|---|
  | below 0.20 | slight agreement |
  | 0.21–0.40 | fair |
  | 0.41–0.60 | moderate |
  | 0.61–0.80 | substantial |
  | above 0.80 | almost perfect |

- **Their result:**
  - The **average κ is about 0.3**, only "fair" agreement. Judges often change their verdict when only the language
    changes.
  - **GPT-4o** was the most consistent, but still far from 1. Its best scores were **0.54** (summaries, Yes/No) and
    **0.32** (question answering, Grade).
  - **GPT-3.5** reached only about **half** of GPT-4o's κ.
  - **Llama-3.3-70B** fell as low as **0.07** (question answering, Yes/No), close to luck.
- **What it means:** if you change only the language, the same judge often gives a different verdict.

#### Metric 2: Cohen's kappa (κ), English vs one other language

- **What it measures:** the same idea as Fleiss' κ, but for **exactly two** raters: the English verdict vs, for
  example, the Telugu verdict.
- **Analogy:** instead of 25 examiners, compare just two, the English copy and the Telugu copy of each paper.
- **Their result:**
  - High-resource European languages agree best with English: **Spanish and German reach 0.30–0.61**.
  - Low-resource languages agree worst. The extreme case is **English vs Telugu = 0.002** (Llama-3.3-70B on maths).
    That is pure luck: knowing the English verdict tells you nothing about the Telugu one.
- **What it means:** the less training data a language has, the less the judge's verdict can be trusted in it.

#### Metric 3: Accuracy (Yes/No format)

- **What it measures:** the share of Yes/No verdicts that are right. Since every answer they judged was correct, a
  right verdict = "Yes".
- **Analogy:** the teacher marks 100 papers that are all correct. How many does the teacher actually pass?
- **Fair value:** 100%.
- **Their use:** to check that a "consistent" judge is not just **consistently wrong**. A judge that says "No" to
  everything in every language has perfect agreement but is useless.

#### Metric 4: Average grade (1–5 format)

- **What it measures:** the mean grade the judge gives to correct answers.
- **Analogy:** the class average for papers that all deserve full marks.
- **Fair value:** 5 out of 5.
- **Their use:** together with accuracy, it checks **quality** while κ checks **consistency**.

#### Metric 5: Accuracy vs consistency (Spearman correlation)

- **What it measures:** do the judges with the best accuracy also have the best consistency? They ranked the five
  judges on both and checked whether the two rankings match. +1 = same order; 0 = no link; −1 = opposite order.
- **Analogy:** is the teacher who marks most correctly also the one who marks most consistently across languages?
- **Their result:** the correlations jumped around:
  - Yes/No format, across the five tasks: **0, 0.6, −0.5, −0.3, 0.7**
  - Grade format: **−0.2, −0.5, 0, 0.5, 0.4**
- **What it means:** **being accurate does not mean being consistent.** You have to check both.

#### Metric 6: Yes/No vs grade (the Δ difference)

- **What it measures:** κ for Yes/No minus κ for grading.
- **Their result:** mostly **positive**. Judges are more consistent with a simple Yes/No than with a 1–5 grade.
- **Analogy:** two teachers agree more on "pass or fail" than on "exactly 3 or 4 out of 5". More options means more
  room to disagree.

#### Extra checks they ran

| Check | Analogy | Their result |
|---|---|---|
| **Bigger models** (Qwen-2.5 from 7B to 72B; smaller vs larger Aya) | Does a more experienced teacher mark more consistently? | **No consistent improvement.** Qwen-2.5 14B was sometimes more consistent than 72B |
| **Multilingual training** (Aya-Expanse) | Does a teacher trained in many languages do better? | **No noticeable improvement** |
| **Prompt with explanation** | Does asking the teacher to explain the mark help? | **Yes, a little** (e.g. κ 0.25 → 0.32 on question answering). A more specific rubric did **not** always help (0.32 → 0.22) |
| **Ensemble** (majority vote of Llama, Qwen and Aya) | Do three teachers voting beat one? | Usually **better than the worst single judge** (e.g. 0.07 → 0.32), but not always (translation 0.078 → 0.073) |

### B3. The base paper's bottom line

> LLM judges are **not yet reliable across languages**. Verdicts change with the language (κ ≈ 0.3), most of all for
> low-resource languages. Bigger or multilingual models don't fix it. Accuracy and consistency don't go together.
> Voting helps somewhat.

**What they did not test:** whether the verdict changes when only the **script** of one language changes, with the same
language and the same words. That gap is where our study comes in.

---

## Part C: Our study, our metrics and our results

### C1. What we did

- **Data:** 300 reading questions from **Belebele**, each with one **correct** and one **wrong** answer.
- **Four scripts, same words:**
  - Urdu script: دو کلو سیب
  - Roman Urdu: *do kilo seb*
  - English: *two kilos of apples*
  - Code-mixed: *do kilo apples*
- **Nine judges** from three companies (Qwen, Llama, Google), at three sizes (small, medium, large).
- **Three experiments** (screening, pointwise, head-to-head) plus a comprehension side check.
- **Follow-up:** Hindi and Nepali on 100 questions, to find out **why**.

**Key difference from the base paper:** we judge **both correct and wrong** answers. So we can test two things:

- Is the judge **fair to right answers**?
- Does it **catch wrong ones**?

*Analogy:* the same paper rewritten in four handwritings. Half the papers are right and half are wrong, and only we
hold the answer key.

**Reading the numbers below:**

- Urdu results use **300 questions**.
- **"Urdu → Roman"** means the number in Urdu script, then the same number in Roman Urdu.
- **"Real"** means the 95% confidence interval excludes "no difference", so it is not luck.

### C2. Our metrics and results, one by one

#### Metric 1: Screening, measured by error detection (AUC)

- **What it measures:** pick one right and one wrong answer; how often does the right one get the higher score?
  - 1.0 = always
  - 0.5 = coin toss
- **Analogy:** before hiring a teacher, give a test. Shuffle right and wrong papers. Can the teacher sort them?
- **Rule:** AUC ≥ 0.70 in Urdu script **and** English, otherwise the judge is flagged "unreliable".
- **Result:** **8 of 9 judges passed.** Llama 3.1 8B failed (AUC 0.65 in Urdu script). It can barely tell right from
  wrong, so its numbers carry no conclusions.

| Judge size | AUC in Urdu script (all 300 questions) |
|---|---|
| Small | 0.57–0.74 |
| Medium | 0.74–0.81 |
| Large | 0.81–0.87 |

- **What it means:** bigger judges are better judges overall. Keep this in mind for Metric 7.

#### Metric 2: Score gap (our version of their "average grade")

- **What it measures:** the average score of the **same correct answer** in Roman Urdu minus its average score in
  Urdu script, out of 10.
- **Analogy:** the same correct essay, handwritten vs typed. If the handwritten copy averages 7.3 and the typed one 7.9,
  the gap is −0.6.
- **Fair value:** 0.
- **Result (Figure 2):**

| Judge | Roman Urdu gap [95% CI] | Code-mixed gap | English gap |
|---|---|---|---|
| Qwen 3.5 9B | **−0.81** [−1.16, −0.47] | −0.91 | +0.34 |
| Gemma 3 12B | **−0.59** [−0.95, −0.24] | −0.86 | +0.57 |
| Qwen3 32B | **−0.82** [−1.07, −0.57] | −0.97 | +1.38 |
| Llama 3.3 70B | **−0.55** [−0.89, −0.21] | −0.59 | +0.43 |
| Gemma 3 27B | **−0.92** [−1.32, −0.53] | −0.99 | +0.08 |
| Qwen3 235B | **−1.26** [−1.59, −0.93] | −1.30 | +1.29 |
| Llama 4 Maverick | **−0.71** [−1.03, −0.42] | −0.85 | +0.87 |
| Gemini 2.5 Flash | **−0.78** [−1.15, −0.42] | −0.96 | +0.48 |
| *Llama 3.1 8B (failed screening)* | *−0.12 [−0.39, 0.15]* | *−0.31* | *+0.21* |

- **What it means:**
  - **Every** judge that passed screening scores the same correct answer **0.55 to 1.26 points lower** in Roman Urdu,
    and every interval is below zero, so it is real.
  - Mixing in English words does **not** help: code-mixed text is penalised as much or more.
  - English is usually scored **higher** than Urdu script.
  - The overall order is **English > Urdu script > Roman Urdu ≈ code-mixed**.
- **Does it hold up?** A full repeat of the small round with fresh calls (the "replication round") pointed the same way:
  Qwen 3.5 9B −0.81 → −1.13, Gemma 3 12B −0.59 → −0.82.

#### Metric 3: Verdict accuracy (their "accuracy")

- **What it measures:** turn each score into **pass (7 or more)** or **fail**. A verdict is right when a correct
  answer passes or a wrong answer fails. Verdict accuracy is the share of right verdicts.
- **Analogy:** out of all the papers, right and wrong, how many did the teacher pass or fail correctly?
- **Fair value:** the same in every script.
- **Result (Figure 3a):**

| Judge | Urdu script → Roman Urdu |
|---|---|
| Qwen 3.5 9B | 66 → 59% |
| Gemma 3 12B | 71 → 61% |
| Qwen3 32B | 72 → 64% |
| Llama 3.3 70B | 76 → **61%** |
| Gemma 3 27B | 69 → 60% |
| Qwen3 235B | 77 → 64% |
| Llama 4 Maverick | 78 → 66% |
| Gemini 2.5 Flash | 85 → 80% |

- **What it means:** the base paper's accuracy measure **drops by 5 to 15 points** for every screened judge, just
  because the script changed. The words are identical.

#### Metric 4: Wrong answers passed

- **What it measures:** the share of **wrong** answers that still score 7 or more.
- **Analogy:** how many failing papers the teacher passes by mistake.
- **Fair value:** as low as in Urdu script.
- **Result (Figure 3b):**
  - Llama 3.3 70B: **34% → 57%**
  - Llama 4 Maverick: 25% → 40%
  - Gemma 3 12B: 39% → 51%
- **What it means:** Roman Urdu writers "get away" with mistakes more often. That may sound kind, but it means a Roman
  Urdu grade **tells you less** about whether the answer is right.
- **Why it happens:** in Roman Urdu the judge squeezes all scores toward the middle. Right answers go **down** and
  wrong answers go **up** (Llama 3.3 70B's wrong answers gained +1.77 points). So right and wrong are harder to tell
  apart.

#### Metric 5: Error detection in each script (AUC again)

- **What it measures:** the same AUC as in screening, compared between Urdu script and Roman Urdu.
- **Result:** it drops for **every** judge:
  - Llama 3.3 70B: .81 → .66
  - Qwen3 235B: .81 → .68
  - Gemini 2.5 Flash: .87 → .81
- **What it means:** in Roman Urdu the judge is simply **worse at its job**, separating right from wrong.

#### Metric 6: Head-to-head win rate

- **What it measures:** the judge sees the **same answer** in Urdu script and Roman Urdu side by side and says "A",
  "B" or "tie". It is asked twice, with the positions swapped. The win rate is how often Roman Urdu wins (a tie counts
  as half).
- **Analogy:** two identical essays, one typed and one handwritten, side by side, then swapped. A fair teacher picks
  each half the time.
- **Fair value:** 50%.
- **Result (Figure 4):**

| Judge | Roman Urdu win rate |
|---|---|
| Qwen 3.5 9B | **14%** |
| Llama 3.3 70B | **17%** |
| Qwen3 235B | 24% |
| Qwen3 32B | 25% |
| Gemma 3 27B | 37% |
| Gemma 3 12B | 40% |
| Gemini 2.5 Flash | 48% |
| Llama 4 Maverick | 49% |

- **What it means:** most judges clearly **prefer the Urdu-script copy** of the very same answer.
- **Careful with Gemini and Maverick:** they look fair (48–49%) only because they answer "tie" about 95% of the time.
  When they do pick, they still mostly pick Urdu script (Gemini 54 of 55 times).
- **Why both orders:** some judges just pick whichever answer comes first (Llama 3.1 8B: 75% of the time). Swapping
  cancels that, so the preference above is about the script, not the position.

#### Side check: Comprehension, and the "not just misreading" test

- **What it measures:** the judge answers each multiple-choice question **itself**, in each script.
- **Analogy:** before blaming the teacher, check that the teacher can read the handwriting.
- **Result:** most judges answer about **15 points fewer** questions correctly in Roman Urdu. For example, Llama 3.3
  70B goes 88 → 73% and Llama 4 Maverick 85 → 66%.
- **The key follow-up:** we kept only the questions the judge answered **correctly in both scripts**, i.e. it clearly
  understood them. The score gap is **still there**: −0.57 (Gemini) to −1.35 (Qwen3 235B), all real.
- **Example (Figure 8):**
  - Llama 3.3 70B picked "grain" itself in both scripts, so it understood the question.
  - As a judge it still gave the correct Roman answer **1** (vs 10 in Urdu script).
  - And it passed the wrong Roman answer with **8** (vs 1 in Urdu script).
- **What it means:** the judge reacts to **how the text looks**, not only to what it understands.

#### Metric 7: Model size (bigger ≠ fairer)

- **What it measures:** the "judge panel" (average of the three judges of each size), compared across sizes.
- **Result (Figure 6):**

| Size | Roman Urdu gap | AUC in Urdu script |
|---|---|---|
| Small | −0.51 | 0.75 |
| Medium | −0.76 | 0.82 |
| Large | −0.92 | 0.89 |

- **What it means:** bigger judges get **better** at the job (AUC up), but **not fairer** (the gap does not shrink).
  The single largest gap came from the largest model, Qwen3 235B (−1.26). The base paper found the same thing:
  bigger ≠ more consistent.

#### Metric 8: The three fixes

| Fix | Analogy | Result |
|---|---|---|
| **"Ignore spelling" prompt** | Telling the teacher "don't mark handwriting" | Barely helps (Llama 3.3 70B −0.55 → −0.53) and makes judges **more lenient**: wrong passes go **up** (Llama 3.3 70B 57 → 67%; Qwen 3.5 9B 41 → 59%) |
| **Convert to Urdu script first** | Typing up the handwritten paper before marking | **Best fix.** Qwen3 32B −0.82 → −0.02; Qwen 3.5 9B −0.81 → +0.07; wrong passes down (Llama 3.3 70B 57 → 37%); AUC back up (.66 → .76). Large judges keep a smaller gap (−0.43 to −0.58) |
| **Judge panel** (average of judges) | Averaging several teachers' marks | **Keeps the bias:** −0.51, −0.76, −0.92. If every teacher shares the same bias, averaging can't remove it |

- **What it means:** the fix that works is to **remove the cause**, the unfamiliar spelling, not to ask the judge to
  behave.

#### Metric 9: Hindi and Nepali (the "why")

- **Why these two:** both are written in **Devanagari**, the same script. But Roman Hindi ("Hinglish") is
  **everywhere** online, while Roman Nepali, like Roman Urdu, is **rare**.
- **Analogy:** two students using the **same** neat handwriting at home. When they write in Latin letters, one uses
  a very common style the teacher sees daily, and the other uses a rare style.
- **Result (same 100 questions; Figure 7):**

| Measure | Urdu | Hindi | Nepali |
|---|---|---|---|
| Judges with a real Roman penalty | 6 / 9 | **0 / 9** | **7 / 9** |
| Roman score gap (mean) | −0.64 | −0.24 | −0.96 |
| Judges penalising code-mixed text | 6 / 9 | 3 / 9 | 8 / 9 |
| Verdict accuracy, native → Roman | 69 → 62% | 69 → 65% | 68 → 57% |
| Comprehension, Roman vs native (points) | −8 to −24 | −12 to +12 | −6 to −29 |
| Head-to-head Roman win rate (mean) | 33% | 36% | 27% |
| Judges failing screening | 1 | 2 | 3 |

- **What it means:**
  - **Same script, opposite result.** The penalty is **not** about Latin letters, and not about Devanagari vs
    Urdu script. It appears where the romanised form is **rare**: Nepali and Urdu, not Hindi.
  - This is our strongest evidence for **familiarity**: judges reward writing they have seen a lot.
  - In Nepali, converting to Devanagari first removed the real penalty for every judge except Llama 4 Maverick.
- **Why "6 of 9" here but "all 8" earlier:** with only 100 questions the confidence intervals are wider, so smaller
  gaps (e.g. Llama 3.3 70B −0.22) no longer clear zero. On 300 questions they do.

#### Extra (for questions only): the base paper's κ on our data

We also computed **their** main metric on our data, from the same scores with no new model calls. It isn't on our
slides, but it shows the link to their work:

- **Cohen's κ, Urdu-script vs Roman-Urdu pass/fail verdicts:**
  - **0.43–0.50** for 7 of 8 screened judges ("moderate"); Gemini 0.72.
  - In plain words: the pass/fail verdict **flips on about 1 answer in 4** just because of the script. For example,
    Llama 3.3 70B's verdicts agree 74%, which is only κ 0.44 once lucky agreement is removed.
- **Native vs Roman, same 100 questions:**
  - Cohen's κ: **Hindi 0.57 > Urdu 0.44 > Nepali 0.38**
  - Fleiss' κ across all four versions: Hindi 0.57, Urdu 0.48, Nepali 0.40
  - Same order as familiarity.

---

## Part D: Their metrics vs ours, side by side

| Base paper's metric | What it found (language changes) | Our version | What we found (only the script changes) |
|---|---|---|---|
| **Fleiss' κ** (languages as raters) | ≈ 0.3: verdicts often change with the language | Fleiss' κ (scripts as raters) | 0.40–0.57: verdicts change even when only the script changes (extra analysis) |
| **Cohen's κ** (English vs one language) | 0.30–0.61 for Spanish/German; 0.002 for Telugu | Cohen's κ (Urdu vs Roman Urdu) | 0.43–0.50; Hindi 0.57 > Urdu 0.44 > Nepali 0.38 (extra analysis) |
| **Accuracy** | Used to check consistency isn't "consistently wrong" | **Verdict accuracy** | Drops 5–15 points in Roman Urdu |
| **Average grade** | Mean grade of correct answers | **Score gap** | −0.55 to −1.26 points in Roman Urdu |
| Low-resource languages are worst | Telugu and Arabic worst | Rare romanised forms are worst | Roman Nepali and Roman Urdu penalised; Roman Hindi not |
| Bigger models don't fix it | Qwen 14B sometimes beats 72B | Bigger models don't fix it | Gap −0.51 → −0.76 → −0.92 by size |
| Ensemble helps (vs the worst judge) | Majority vote raises κ | Judge panel | Keeps the shared bias. Voting can raise agreement but cannot remove a bias every judge shares |
| Better prompting helps a little | Asking for explanations raised κ | "Ignore spelling" prompt | Barely helps and makes judges more lenient |
| Accuracy ≠ consistency | No reliable correlation | Good judge ≠ fair judge | Larger judges have higher AUC but no smaller gap |
| — (not measured) | — | **Wrong answers passed** | 34% → 57% (Llama 3.3 70B) |
| — (not measured) | — | **Head-to-head win rate** | Most judges pick Roman Urdu only 14–40% of the time |
| — (not measured) | — | **Screening** | 1 judge fails in Urdu, 2 in Hindi, 3 in Nepali |

**In one line:** they showed that verdicts **change** when the language changes. We show they change even when **only
the script** changes, and we show the **direction**: the Roman version always loses, and wrong Roman answers slip
through.

---

## Part E: The whole story in 10 sentences

1. LLM judges mark answers for chatbots, leaderboards and training, so their fairness matters.
2. The base paper showed that judges give different verdicts in different languages (κ ≈ 0.3), worst for low-resource
   languages.
3. We asked a narrower question: does the verdict change when only the **script** of one language changes?
4. We wrote 300 Belebele answers in Urdu script, Roman Urdu, English and code-mixed text, with the same words, and gave
   them to nine judges.
5. Every screened judge scored the same correct answer **0.55–1.26 points lower** in Roman Urdu. Its **accuracy fell
   5–15 points**, and more wrong answers passed (e.g. 34% → 57%).
6. Side by side, most judges preferred the Urdu-script copy (often only 14–25% for Roman Urdu, where 50% is fair).
7. The penalty stayed even on questions the judge understood, so it reacts to **how the text looks**.
8. Bigger judges were better but **not fairer**. "Ignore spelling" made them more lenient. **Converting to Urdu script
   first** worked best.
9. Hindi and Nepali share a script, yet Roman Hindi was not penalised and Roman Nepali was. The bias follows **how
   familiar** the romanised form is.
10. So: test every judge in every script and language, convert romanised text before judging, and keep a human in the
    loop for decisions about people.
