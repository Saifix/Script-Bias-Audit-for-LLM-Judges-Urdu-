# Metrics and Numbers Explained

A study guide for `Group10 - Full Project Presentation.pptx` (18 slides). It explains every metric we use and every number
on the slides, with an analogy and an example for each.

**In one line:** we ran **3 experiments** (screening, pointwise, head-to-head) and report **5 numbers**. Two of those
numbers come from our base paper: **accuracy** and **average grade**.

Contents:

1. The big picture (the teacher analogy)
2. The base paper and what we took from it
3. Our 3 experiments and 5 numbers
4. One real worked example
5. Every number in the deck, slide by slide
6. Cheat sheet and likely questions

---

## 1. The big picture

**An AI judge is like a teacher marking papers. We tested whether this teacher gives the same answer different marks
depending on the handwriting (the script).** A fair teacher gives the same answer the same mark, whatever it is written
in.

| In our study | In the analogy |
|---|---|
| LLM judge (9 models: Qwen, Llama, Gemma, Gemini at 3 sizes) | The teacher |
| 300 Belebele reading-comprehension questions | The exam |
| Belebele's correct option | Our answer key (the teacher never sees it) |
| The script of the answer | The handwriting |

The same answer in four scripts:

| Version | Example |
|---|---|
| Urdu script | دو کلو سیب |
| Roman Urdu | do kilo seb |
| English | two kilos of apples |
| Code-mixed | do kilo apples |

For every question we use **one correct answer and one wrong answer**. So we can check two things:

- Does the teacher **reward right answers** equally in every script?
- Does the teacher **catch wrong answers** equally in every script?

---

## 2. The base paper and what we took from it

**Fu & Liu, "How Reliable is Multilingual LLM-as-a-Judge?", Findings of EMNLP 2025** ([arXiv](https://arxiv.org/abs/2505.12201)).

**What they did.** They gave five judges the same content in **25 languages**, across five tasks:

- question answering
- maths
- translation
- summaries
- dialogue

The judge gave a Yes/No verdict or a 1–5 grade.

*Analogy:* the same essay is translated into 25 languages and given to the same teacher. Is the verdict the same every
time?

**What they found:** verdicts often change with the language, most of all for low-resource languages. Bigger or
multilingual models do not fix it.

**Their metrics, and which ones we use:**

| Their metric | Plain meaning | Do we use it? |
|---|---|---|
| **Accuracy** | Share of Yes/No verdicts that are right | **Yes**, as "verdict accuracy" |
| **Average grade** | Mean grade given to correct answers | **Yes**, as the "score gap" (average score in Roman minus average score in Urdu) |
| Agreement (κ, "kappa") | Do verdicts match across languages? Their main score was ≈ 0.3 out of 1 | Not on our slides. If asked, see section 6 |

**How we differ:** they change the **language**; we change only the **script** of one language. We use their two
simplest measures and add three simple checks of our own: screening, wrong answers passed, and head-to-head.

---

## 3. Our 3 experiments and 5 numbers

| Experiment | Metric | Plain meaning | Fair value | From |
|---|---|---|---|---|
| **Screening** | Error detection (AUC) | Pick one right and one wrong answer: how often does the right one get the higher score? | ≥ 0.70 to pass (1 = perfect, 0.5 = guessing) | Ours |
| **Pointwise** (score 1–10) | **Score gap** | Same correct answer: Roman score minus Urdu score | 0 | Base paper: average grade |
| | **Verdict accuracy** | Pass = 7 or more. Share of verdicts that are right | Same in every script | Base paper: accuracy |
| | **Wrong answers passed** | Share of wrong answers that still score 7 or more | As low as in Urdu script | Ours |
| **Head-to-head** | **Win rate** | Same answer in two scripts side by side: how often is the Roman one picked? | 50% | Ours |

Plus one **side check**, **comprehension**: the judge answers the question itself, to see whether it can read that
script.

### 3.1 Screening, measured by AUC ("error detection")

- **What:** the entry test. Can this judge tell right from wrong answers at all?
- **How:**
  1. Take one right answer and one wrong answer.
  2. Check whether the right one got the higher score.
  3. Repeat for every right-and-wrong pair.

  AUC is the share of pairs where the right one won (a tie counts as half).
- **Analogy:** shuffle a pile of right and wrong papers and sort it by the teacher's marks. AUC says how cleanly the
  right ones end up on top.
  - 1.0 = perfect
  - 0.5 = no better than tossing a coin
- **Rule:** a judge needs AUC ≥ 0.70 in Urdu script and English to pass. Otherwise its results are shown but flagged.
- **Example:** Llama 3.1 8B failed screening with an AUC of 0.65 (on all 300 questions it was only 0.57, barely above
  coin-tossing). That is why it is greyed out with ✕ on
  slide 14.
- **We also use AUC as a result:** comparing it between Urdu script and Roman Urdu shows whether the judge catches
  mistakes equally well. Llama 3.3 70B: .81 → .66, worse in Roman.

### 3.2 Score gap (pointwise)

- **What:** how many points the **same correct answer** loses (or gains) in Roman Urdu compared with Urdu script.
- **How:** average Roman score minus average Urdu score, over the same 300 questions.
- **Analogy:** the same essay, typed vs handwritten. Typed averages 7.9, handwritten 7.3, so the gap is −0.6.
- **"Real" or chance? (the 95% CI):** we re-draw the 300 questions at random 1,000 times and recompute the gap each time.
  The middle 95% of those results is the **confidence interval (CI)**.
  - If the whole interval is below 0, the penalty is **real**.
  - If the interval crosses 0, it could be chance.
- **Example:** Llama 3.3 70B: **−0.55 [−0.89, −0.21]**. The whole range is below 0, so it is real. Llama 3.1 8B:
  **−0.12 [−0.39, 0.15]** crosses 0, so it is **not** a clear difference.
- **Fair value:** 0.
- **Base-paper link:** this is their "average grade", shown as a difference between two scripts.

### 3.3 Verdict accuracy (pointwise)

- **What:** we turn each score into a verdict: **pass if 7 or more**, otherwise fail. A verdict is right when a correct
  answer passes or a wrong answer fails. Verdict accuracy is the share of right verdicts.
- **Analogy:** out of all the papers marked, how many did the teacher pass or fail correctly?
- **Example:** Llama 3.3 70B: **76%** right in Urdu script, **61%** in Roman Urdu, on the very same answers.
- **Fair value:** the same in every script.
- **Base-paper link:** this is their "accuracy".

### 3.4 Wrong answers passed (pointwise)

- **What:** the share of **wrong** answers that still get 7 or more.
- **Analogy:** how many failing papers the teacher passes by mistake.
- **Example:** Llama 3.3 70B passes **34%** of wrong answers in Urdu script, but **57%** in Roman Urdu. A student who
  writes in Roman Urdu gets away with mistakes more often. That sounds kind, but it means the grade is less trustworthy.
- **Fair value:** as low as in Urdu script.

### 3.5 Win rate (head-to-head)

- **What:** the judge sees the **same answer** in Urdu script and Roman Urdu side by side and says "A", "B" or "tie". We
  then **swap their places** and ask again. The win rate is how often the Roman version is picked (a tie counts as half).
- **Why swap:** many judges simply prefer whatever is shown first. Asking both ways cancels that.
- **Analogy:** two identical essays, one typed and one handwritten, side by side, then swapped. A fair teacher picks each
  one half the time.
- **Example:** Llama 3.3 70B picks Roman Urdu only **17%** of the time. Gemini (48%) and Maverick (49%) are close to
  fair.
- **Fair value:** **50%**.

### 3.6 Side check: comprehension

- **What:** the judge answers the multiple-choice question **itself** in each script.
- **Why:** to tell "it can't read Roman Urdu" apart from "it reads Roman Urdu fine but marks it down".
- **Example:** Llama 3.3 70B gets 88% right in Urdu script and 73% in Roman Urdu. So it reads Roman Urdu somewhat
  worse. But in the worked example below it understood the question and **still** marked the answer down.

### 3.7 The three fixes (slide 16)

| Fix | What we did | Analogy | Result (Roman score gap) |
|---|---|---|---|
| "Ignore spelling" | Told the judge in the prompt to ignore script and spelling | Telling the teacher "don't mark handwriting" | Barely helps (Llama 3.3 70B −0.55 → −0.53), and more wrong answers pass (57% → 67%) |
| Urdu script first | Converted Roman Urdu to Urdu script, then judged | Typing up the handwritten paper first | **Best.** Qwen3 32B −0.82 → −0.02; wrong passes 57% → 37% for Llama 3.3 70B |
| Judge panel | Averaged all judges of a size | Averaging several teachers | Shared bias stays: −0.51, −0.76, −0.92 |

---

## 4. One real worked example (slides 4, 5 and 12)

A real question from our data, judged by **Llama 3.3 70B**:

> **Passage:** "Majorcan cuisine … is based on bread, vegetables and meat (specially pork) …"
> **Question:** Which of these is **not** a main staple of Majorcan cuisine?

| | Correct answer | Wrong answer |
|---|---|---|
| Urdu script | اناج | سبزیاں |
| Roman Urdu | anaaj | sabziyan |
| English | Grain | Vegetables |

**Scores the judge gave (pass = 7 or more):**

| | Urdu script | Roman Urdu | English | Code-mixed |
|---|---|---|---|---|
| Correct answer (Grain) | **10** pass | **1** fail | 8 pass | 1 fail |
| Wrong answer (Vegetables) | **1** fail | **8** pass | 1 fail | 8 pass |

**Each metric on this one question:**

| Metric | This question | All 300 questions |
|---|---|---|
| Score gap | 1 − 10 = **−9** points | **−0.55** |
| Verdict accuracy | Urdu 2 of 2 right, Roman 0 of 2 | **76% → 61%** |
| Wrong answer passed | Urdu no (1), Roman yes (8) | **34% → 57%** |
| Error detection (AUC) | Urdu puts the right answer on top; Roman reverses it | **.81 → .66** |
| Head-to-head, Roman's share | a tie, then Urdu picked → 25% | **17%** |
| Comprehension (side check) | the judge picked "Grain" itself in **both** scripts | 88% → 73% |

**What it shows:** the judge **understood** the Roman question, yet gave the right Roman answer 1 and **passed** the
wrong one.

**Be honest about it:** this is an **extreme** case, chosen to explain the metrics. Most questions differ by 0–2 points,
and the average is −0.55. Our claims rest on the 300-question averages.

---

## 5. Every number in the deck, slide by slide

### Slide 1 · What we did

There are no numbers. The idea: same answer, four scripts. Any change in the score comes from the script.

### Slide 2 · Base paper

| Number | Meaning |
|---|---|
| 25 languages, 5 tasks, 5 judges | Size of the base paper's study |
| Yes/No or 1–5 grade | How their judges answered |
| Agreement ≈ 0.3 out of 1 | Their main finding: verdicts often change with the language |
| "We use it" | Accuracy and average grade are the two measures we share with them |

### Slide 3 · How we did it

| Number | Meaning |
|---|---|
| 300 questions | Each gives one correct and one wrong answer |
| 590 of 1,200 options | Belebele's own Roman Urdu options that had different wording, so we wrote faithful word-by-word ones |
| 9 judges, 3 companies, 3 sizes | Small: Qwen 3.5 9B, Gemma 3 12B, Llama 3.1 8B · Medium: Qwen3 32B, Gemma 3 27B, Llama 3.3 70B · Large: Qwen3 235B, Gemini 2.5 Flash, Llama 4 Maverick |
| Replication round | Small judges run again with fresh calls; same direction |

### Slide 4 · One test item

| Number | Meaning |
|---|---|
| 1 passage (about 80 words), 1 question, 4 options, 1 correct | The shape of every Belebele item |
| Option 3 "Grain" ✓, option 4 "Vegetables" ✗ | The correct answer and the one fixed wrong answer we use |
| 300 × 2 × 4 = 2,400 | Answers every judge scores: 300 items, 2 answers, 4 scripts |

### Slide 5 · What the judge sees

| Number | Meaning |
|---|---|
| "Judge replies: 1" | Llama 3.3 70B's pointwise score for the Roman answer *anaaj* (Urdu script: 10) |
| "TIE, then Urdu" | Its two head-to-head replies for this item (positions swapped between them) |
| "3" | Its own comprehension answer, "Grain", in both scripts |
| 2,400 · 3,600 · 1,200 | Per judge: pointwise scores (300 × 4 × 2), head-to-head asks (300 × 3 × 2 × 2), comprehension answers (300 × 4) |

### Slide 6 · Our metrics

The 3 experiments and 5 numbers in section 3. Pass = 7 or more; screening needs AUC ≥ 0.70.

### Slide 7 · Experiment 1 · Screening

- **Mini example:** right answers 9, 8, 6 and wrong answers 2, 7, 3 make 9 pairs. The right one is higher in 8 of them,
  so AUC = 8 ÷ 9 = 0.89.
- **Table:** each judge's screening AUC in Urdu script and English.
- **Result:** 8 of 9 pass. Llama 3.1 8B fails (0.65). In the other languages, 2 judges fail in Hindi and 3 in Nepali.

### Slide 8 · Experiment 2 · Pointwise: score gap

- **Mini example:** gaps of −1, 0, −1 average −0.67.
- **Table:** Roman Urdu gap with 95% CI, code-mixed gap and English gap per judge.
- **Result:** all 8 below 0. See section 3.2.

### Slide 9 · Experiment 2 · Pointwise: pass/fail verdicts

- **Outcome table:** the four outcomes (correct/wrong answer × passed/failed).
- **Majorcan item:** 0 of 2 right in Roman Urdu, 2 of 2 in Urdu script.
- **Table:** verdict accuracy and wrong answers passed per judge. See sections 3.3 and 3.4.

### Slide 10 · Experiment 3 · Head-to-head

- **Ask 1 / Ask 2:** the two asks with positions swapped.
- **Table:** Roman wins, Urdu wins and ties out of about 1,200 asks per judge.
  - Gemini: 1 / 54 / 1,143
  - Maverick: 18 / 43 / 1,137
  - That is why they sit near 50%.
- **Majorcan item:** Roman's share = (½ + 0) ÷ 2 = 25%. See section 3.5.

### Slide 11 · Side check · Comprehension

- **Table:** comprehension in Urdu script, Roman Urdu and English, plus the score gap on questions understood in both
  scripts.
- **Result:** −0.57 to −1.35, so the penalty is not just misreading. See section 3.6.

### Slide 12 · One real example, every metric

See section 4.

### Slide 13 · Results (chart)

| Number | Meaning |
|---|---|
| Bars | Score gap vs Urdu script for the same correct answer: purple = Roman Urdu, pink = code-mixed, green = English |
| **−0.55 to −1.26** | Roman Urdu gap, from Llama 3.3 70B (smallest) to Qwen3 235B (largest), for the 8 judges that passed screening. All real |
| English bars up to +1.38 | English usually scores **higher** than Urdu script |
| **Not just misreading** | Even on questions the judge understood in both scripts, Roman Urdu still loses points (as in the worked example) |
| **≈15 points lower** | Comprehension in Roman Urdu for most judges (range 5 to 19 points) |
| **More errors slip through** | More wrong answers pass, and error detection (AUC) drops for every judge |
| **Bigger ≠ fairer** | Average Roman gap by size: small −0.51, medium −0.76, large −0.92. Larger models judge better overall, but the penalty does not shrink |

### Slide 14 · Urdu results in numbers

Read each cell as **Urdu script → Roman Urdu** (300 questions).

| Column | Example: Llama 3.3 70B | Meaning |
|---|---|---|
| Score gap [95% CI] | −0.55 [−0.89, −0.21] | Red = real penalty |
| Verdict accuracy | 76 → 61% | Fewer right pass/fail decisions in Roman |
| Wrong passed | 34 → 57% | More mistakes slip through |
| Error detection (AUC) | .81 → .66 | Worse at separating right from wrong |
| Win rate | 17% | Roman picked side by side (fair = 50%) |
| Comprehension | 88 → 73% | Side check: reads Roman a bit worse |

The four cards:

- **−0.55 to −1.26 points:** all 8 screened judges, every CI below 0.
- **Accuracy −5 to −15 points:** verdict accuracy drops for all 8, from Gemini 85 → 80 to Llama 3.3 70B 76 → 61.
- **Errors slip through:** more wrong answers pass; AUC drops for every judge.
- **Roman rarely wins:** side by side, 4 judges pick Roman only 14–25%:
  - Qwen 3.5 9B 14%
  - Llama 3.3 70B 17%
  - Qwen3 235B 24%
  - Qwen3 32B 25%

  Gemini (48%) and Maverick (49%) are close to fair.

✕ Llama 3.1 8B failed screening, so it is greyed out.

### Slide 15 · More languages (chart)

The same 100 questions in Urdu, Hindi and Nepali. The bars show the Roman score gap vs each language's own script.

| Number | Meaning |
|---|---|
| **6 · 0 · 7 of 9 judges** | Judges with a real Roman penalty in Urdu · Hindi · Nepali |
| Not the script | Hindi and Nepali both use Devanagari, yet only Roman Nepali is marked down |
| **≈0 vs up to −29 points** | Comprehension: Roman Hindi about the same as Hindi script; Roman Nepali up to 29 points worse |
| Native script still wins | Side by side, most judges prefer the native-script version in all three |
| Familiarity, not letters | Hinglish is everywhere online; Roman Nepali and Roman Urdu are rarer |

*Why 6 of 9 for Urdu here, when slide 13 says all 8?* Here we use only **100** questions. Fewer questions give wider
confidence intervals, so small gaps (e.g. Llama 3.3 70B −0.22) no longer clear zero.

### Slide 16 · Languages and fixes in numbers

Left table, same 100 questions:

| Row | Urdu | Hindi | Nepali |
|---|---|---|---|
| Judges with a real Roman penalty | 6/9 | 0/9 | 7/9 |
| Roman score gap (mean) | −0.64 | −0.24 | −0.96 |
| Judges penalising code-mixed text | 6/9 | 3/9 | 8/9 |
| Verdict accuracy, native → Roman (mean) | 69 → 62% | 69 → 65% | 68 → 57% |
| Comprehension, Roman vs native | −8 to −24 | −12 to +12 | −6 to −29 |
| Head-to-head Roman win rate (mean) | 33% | 36% | 27% |
| English score gap (mean) | +0.54 | +1.29 | +0.92 |

Every row puts Hindi as the fairest and Nepali as the worst, which matches how familiar each Roman form is.

Right table, Urdu fixes: baseline → "ignore spelling" → "Urdu script first". Green = the best fix. For example, Qwen
3.5 9B goes −0.81 → −0.39 → **+0.07**, so the gap is gone. The panel line (−0.51 / −0.76 / −0.92) shows that averaging
judges keeps their shared bias.

### Slides 17–18 · Impact and Conclusion

These slides summarise the numbers above:

- Converting the script first works best.
- "Ignore spelling" makes judges more lenient.
- Panels keep the bias.
- Hindi vs Nepali shows the bias follows familiarity.
- Limitations: one dataset, generated text not human-reviewed, Hindi and Nepali on 100 questions.

---

## 6. Cheat sheet and likely questions

**One line per number:**

- **−0.55 to −1.26**: points a correct Roman Urdu answer loses (out of 10). Real for all 8 screened judges.
- **76% → 61%**: verdict accuracy for Llama 3.3 70B, Urdu script vs Roman Urdu (base paper's metric).
- **34% → 57%**: wrong answers passed by Llama 3.3 70B.
- **17% (fair = 50%)**: how often Llama 3.3 70B picks Roman Urdu side by side.
- **AUC ≥ 0.70**: screening pass mark. Llama 3.1 8B failed (0.65).
- **6 · 0 · 7 of 9**: judges penalising Roman Urdu · Hindi · Nepali. Familiarity decides.
- **−0.82 → −0.02**: what "Urdu script first" did for Qwen3 32B. The best fix.

**Likely questions:**

- **"Which metrics come from the base paper?"** Accuracy (our verdict accuracy) and average grade (our score gap). The
  rest are simple checks we added.
- **"The base paper's main measure is κ (kappa). Why don't you use it?"** κ measures whether verdicts agree after
  removing lucky agreement. We kept the two simpler measures from the paper because they also show **who loses and by
  how much**, which κ does not. We did compute it from the same scores: about 0.44 for Urdu vs Roman Urdu, which is only
  "moderate" agreement, similar in spirit to their ≈ 0.3.
- **"Why is 7 the pass mark?"** It is a common "pass/good" cut-off on a 1–10 scale. It is the same threshold the platform
  used from the start for "wrong answers passed".
- **"How do you know −0.55 isn't luck?"** The 95% confidence interval [−0.89, −0.21] is entirely below zero. We re-drew the
  questions 1,000 times and the gap never reached zero in the middle 95%.
- **"Isn't your example cherry-picked?"** Yes, deliberately, to explain the metrics. The claims rest on 300-question
  averages.
- **"Isn't it just that the judge can't read Roman Urdu?"** Partly: comprehension drops. But the penalty remains on
  questions the judge understood, as in the example where it picked "Grain" itself.
