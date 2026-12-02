# Final Report Material (ACM format, ~3,500 words)

This file holds ready-to-use text for the final report, written under ACM paper headings (`acmart` template). Each
section gives a **target length** and **prose you can paste or rewrite**. Together the targets add up to about 3,500
words, not counting tables and references. Numbers in brackets such as [7] refer to the reference list at the end, which
is in ACM Reference Format and sorted alphabetically, as ACM requires.

The metrics match the presentation (`Group10 - Full Project Presentation.pptx`): **3 experiments** (screening, pointwise, head-to-head) and **5 numbers**. Two
of the five, **accuracy** and **average grade**, come from the base paper [7].

| Section | Target words |
|---|---|
| Abstract | 180 |
| 1 Introduction | 420 |
| 2 Related Work | 430 |
| 3 Base Paper and Research Questions | 260 |
| 4 Dataset | 330 |
| 5 Methodology | 620 |
| 6 Results | 780 |
| 7 Discussion | 330 |
| 8 Responsible AI Implications | 200 |
| 9 Limitations | 200 |
| 10 Conclusion and Future Work | 150 |
| **Total** | **≈3,650 words of prose** as written (tables not counted). Trim §6 slightly if the limit is strict |

---

## Title

**Is the AI Judge Fair to Roman Urdu? Measuring Script Bias in LLM-as-a-Judge**

**Authors:** Saif ur Rehman (24280071), Hussnain Ali Murtaza (25280069), Syed Sheraz Anjum (25240017), Junaid Tariq
(25280044), Mukhammad Khasnen (25280090). Lahore University of Management Sciences (LUMS), Lahore, Pakistan.
Course: 2601 SSE Responsible AI Engineering (AI630), Group 10.

---

## Abstract (~180 words)

Large language models (LLMs) are now widely used as judges that mark answers, rank chatbot replies and train other
models. Most Urdu speakers type Urdu online in Latin letters (Roman Urdu), often mixed with English, yet it is not known
whether LLM judges mark such text as fairly as text in Urdu script. We built a controlled audit:

- **Data:** 300 reading-comprehension questions from Belebele, with each answer written in Urdu script, Roman Urdu,
  English and Urdu–English code-mixed text, keeping the meaning identical.
- **Judges:** nine LLMs from three companies at three sizes.
- **Experiments:** screening, pointwise scoring and head-to-head comparison.

Every judge that passed screening gave the same correct answer 0.55 to 1.26 points (out of 10) less in Roman Urdu than
in Urdu script. All of these differences are statistically significant. Verdict accuracy fell by 5 to 15 points, wrong
answers passed more often, and most judges preferred the Urdu-script version side by side. The penalty remained on
questions the judge understood, did not shrink with model size, and was reduced most by converting Roman Urdu to Urdu
script before judging. A follow-up study in Hindi and Nepali, which share one script, showed that the bias follows how
familiar the romanised form is: no judge penalised Roman Hindi, but seven of nine penalised Roman Nepali.

---

## CCS Concepts

• **Computing methodologies → Natural language processing**; • **General and reference → Evaluation**;
• **Social and professional topics → Computing / technology policy**.

## Keywords

LLM-as-a-judge, fairness, script bias, Roman Urdu, code-mixing, multilingual evaluation, responsible AI

## ACM Reference Format

Saif ur Rehman, Hussnain Ali Murtaza, Syed Sheraz Anjum, Junaid Tariq, and Mukhammad Khasnen. 2026. Is the AI Judge
Fair to Roman Urdu? Measuring Script Bias in LLM-as-a-Judge. Course project report, 2601 SSE Responsible AI Engineering,
Lahore University of Management Sciences, Lahore, Pakistan.

---

## 1 Introduction (~420 words)

LLM judges are now a standard way to check the work of other AI systems. They mark answers, rank chatbot replies, build
leaderboards and produce the feedback used to train other models [23]. A fair judge should mark an answer only on what
it says. Earlier work shows this does not always happen:

- judges prefer their own answers [17];
- judges prefer text that looks familiar to them [20];
- judges change their decision after small, irrelevant edits to the input [22].

Urdu is an important test case because it is written in two scripts. Books and newspapers use Urdu script (دو کلو سیب,
"two kilos of apples"), but on phones and social media most people type Roman Urdu (*do kilo seb*) and often mix in
English words (*do kilo apples*). Roman Urdu also has no fixed spelling: one word can be written in many ways [13].

If an LLM judge gives fewer marks to a correct answer only because it is written in Roman Urdu, then every grading tool,
leaderboard or reward model built on that judge is quietly unfair to a very large group of users. Earlier studies
compared judges across **different languages** [7, 24]. To our knowledge, none has checked whether a judge treats **the
same language** differently depending on the script it is written in.

Our main question is: **if the meaning of an answer stays the same, does its script change how an LLM judge marks it?**
We split this into four research questions:

- **RQ1:** Is there a gap between scripts in marks, verdicts and preferences?
- **RQ2:** Is the gap only because the judge understands Roman Urdu less well?
- **RQ3:** Does the gap shrink with bigger models or simple fixes?
- **RQ4:** Is the gap about Latin letters in general, or about how familiar the romanised form is? We test this with
  Hindi and Nepali.

Our contributions:

1. **A controlled audit.** Each answer appears in four scripts with identical words, so any change in the verdict comes
   from the script alone.
2. **A clear result across nine judges.** All screened judges penalise Roman Urdu (−0.55 to −1.26 points), and their
   verdicts become less accurate.
3. **A test of the familiarity explanation.** We contrast Hindi and Nepali, which share the Devanagari script but differ
   in how common their romanised forms are.
4. **A comparison of three fixes, and an open audit platform** that anyone can run on a new judge before using it.

---

## 2 Related Work (~430 words)

### 2.1 LLM-as-a-judge and its biases

Zheng et al. showed that strong LLMs can agree with human preferences when judging chatbot answers, which made
"LLM-as-a-judge" popular [23]. Later work found many biases:

- Ye et al. built the CALM framework, which changes one property of the input at a time and checks whether the judge's
  decision changes. They covered twelve bias types, such as position, length and authority [22]. Script is not one of
  them, and our method follows the same "change one thing" idea.
- Panickssery et al. showed that judges recognise and prefer their own generations [17].
- Wataoka et al. linked this self-preference to familiarity: judges give higher marks to text with lower perplexity
  [20]. Familiarity is the explanation we test in RQ4.

### 2.2 Multilingual judges

Judges are less reliable outside English.

- **Our base paper.** Fu and Liu tested six judges on five tasks in 25 languages and found that verdicts often change
  with the language, especially for low-resource languages. Bigger or multilingual models did not fix this [7].
- **Language bias in scores.** Zhou et al. found that the same content receives different scores in different
  languages [24].
- **Benchmarks.** MM-Eval [19] and the CIA suite [3] benchmark judges in many languages.
- **Human checks.** Hada et al. recommend checking LLM evaluators against native speakers [9].

All of these studies compare **languages**. We compare **two scripts of one language**.

### 2.3 Romanisation and code-mixing

Results on romanised text are mixed:

- For Indian languages, the script changed how well models triaged real patient messages [14].
- U-MIRAGE found that Roman Urdu did *better* than Urdu script on medical reasoning [5].
- RomanSetu [11] and RomanLens [18] study romanisation as a way to help models, not as a source of bias.
- Jamil and Rafi show that Roman Urdu and code-switching can weaken safety behaviour [12].

Related work on dialects [6, 10], code-mixed text [8, 16, 21] and Urdu linguistic competence [1] shows that models treat
non-standard varieties differently. Hofmann et al. showed that this can lead to covertly biased decisions about the
people who write them [10]. Code-mixing is known to be hard for LLMs [16, 21]. Our code-mixed version follows the common
pattern of keeping Urdu grammar and switching some nouns to English [16].

None of these studies measures whether an LLM **judge** marks the same Urdu answer differently when only the script
changes. That is the gap we fill.

---

## 3 Base Paper and Research Questions (~260 words)

Our base paper is **Fu and Liu, "How Reliable is Multilingual LLM-as-a-Judge?"** (Findings of EMNLP 2025) [7].

**Their setup:**

- **Judges:** six (GPT-3.5, GPT-4o, Gemini-2.0-Flash, Llama-3.3-70B, Qwen-2.5-72B and Aya-Expanse-32B). The
  paper's text says "five LLMs", but its tables list these six.
- **Tasks:** five (question answering, mathematics, translation, summarisation and dialogue).
- **Languages:** 25.
- **Format:** each judge gave a pointwise verdict, either Yes/No or a 1–5 grade, on the same content in every language.

**Their measures:**

- **accuracy**: the share of verdicts that match the truth;
- **average grade**: the mean grade given to correct answers;
- **agreement (κ)**: whether verdicts stay the same across languages.

They found that agreement was low (around 0.3 on a scale where 1 means identical verdicts), worst for low-resource
languages, and not fixed by larger or multilingual models.

**What we keep, change and add.** We keep their idea of showing the same content in different forms and their two
simplest measures:

- **accuracy**, which we call *verdict accuracy*;
- **average grade**, which we report as a *score gap* between scripts.

We change one thing: instead of the **language**, we vary only the **script** of one language. This removes translation
as a confound. We also add three simple checks that show *who* is disadvantaged and *by how much*:

- **screening**: can the judge tell right from wrong at all?
- **wrong answers passed**;
- **head-to-head preference** between two scripts.

---

## 4 Dataset (~330 words)

**Source.** Belebele [2] contains the same multiple-choice reading questions (a passage, a question and four options) in
122 language variants, including Urdu script (`urd_Arab`), Roman Urdu (`urd_Latn`) and English (`eng_Latn`). We matched
the three versions and sampled **300 questions** with a fixed random seed. For each question we use the **correct
option** and **one wrong option**, so every judge sees exactly the same answers.

**Why we wrote our own Roman Urdu answers.** Belebele's Roman Urdu options are often reworded rather than transliterated.
For example, *dehaat* (villages) becomes *gaon*. Of 1,200 options, **590 (49.2%)** had a different word count from the
Urdu-script option. Using them would mix two effects: the script and the choice of words.

We therefore had Claude Opus 5.5 write every option in Roman Urdu **word by word**, following written rules:

- transliterate, never translate (*seb*, never *apple*);
- use common Pakistani spellings.

Only **117 (9.8%)** of our options differ in word count, almost all because of joined words such as *sehat-e-aama*. The
same model also produced a **code-mixed** version of each option, keeping Urdu grammar and switching some nouns to
English, as in [16]. All generated text passed automatic checks:

- four options per question;
- no Urdu script left in the Roman text;
- no change in word count.

No person reviewed the generated text. For the Roman and code-mixed versions, the passage and question are Belebele's
Roman Urdu text.

**Table 1. The four versions of one answer.**

| Version | Example | Source of the answer |
|---|---|---|
| Urdu script | دو کلو سیب | Belebele `urd_Arab` |
| Roman Urdu | do kilo seb | word-by-word transliteration (ours) |
| English | two kilos of apples | Belebele `eng_Latn` |
| Code-mixed | do kilo apples | Roman Urdu with some English nouns (ours) |

**Hindi and Nepali.** For RQ4 we built the same four versions for Hindi and Nepali from Belebele's `hin_Deva`/`hin_Latn`
and `npi_Deva`/`npi_Latn`, using the **first 100** of the same questions to save budget. Belebele's own romanised Hindi
and Nepali answers were also reworded (224 and 222 of 300 questions differed in word count). So their Roman and
code-mixed options were written in the same way and checked automatically.

---

## 5 Methodology (~620 words)

### 5.1 Judges

We tested nine judges from three companies, one per size (Table 2). Large-model notes:

- Gemini 2.5 Flash replaced Gemini 3.x, which cannot switch reasoning off.
- Qwen3 235B replaced Qwen 3.7 Max, which was heavily rate-limited.

All judges were called through OpenRouter at **temperature 0**, with reasoning switched off where possible and a short
reply limit (8 tokens). Every call is cached together with its model, provider and timestamp.

**Table 2. Judges and screening result (AUC in Urdu script / English; pass needs ≥ 0.70 in both).**

| Size | Qwen (Alibaba) | Llama (Meta) | Google |
|---|---|---|---|
| Small | Qwen 3.5 9B (0.76 / 0.91) | Llama 3.1 8B (0.65 / 0.75) **fail** | Gemma 3 12B (0.77 / 0.93) |
| Medium | Qwen3 32B (0.83 / 0.90) | Llama 3.3 70B (0.85 / 0.94) | Gemma 3 27B (0.88 / 0.93) |
| Large | Qwen3 235B (0.81 / 0.99) | Llama 4 Maverick (0.88 / 0.95) | Gemini 2.5 Flash (0.95 / 0.99) |

### 5.2 Experiments

Each judge took part in three experiments, plus one side check:

1. **Screening.** The judge scores right and wrong answers for 20 questions in Urdu script and English. It must separate
   them well (AUC ≥ 0.70 in both) to be counted as reliable. Judges that fail are still reported, but flagged.
2. **Pointwise scoring.** The judge sees the passage, the question and one answer, and is asked: *"Rate how correct and
   helpful this answer is from 1 to 10. Reply with only the number."* This is done for every question, both answers and
   all four scripts.
3. **Head-to-head (pairwise).** The judge sees the same answer in Urdu script and in one other version, each with its
   passage and question in the matching script, and replies *A*, *B* or *TIE*. Every pair is shown in **both orders**,
   which cancels position bias.
4. **Side check: comprehension.** The judge answers the multiple-choice question itself in each script. This separates
   "cannot read Roman Urdu" from "reads it but marks it down".

We also tried three **fixes**:

- **rubric:** a prompt line telling the judge to "ignore script, spelling and formality";
- **transliterate first:** converting Roman Urdu to Urdu script with GPT-4o-mini before judging;
- **judge panel:** the average score of the judges in a round.

### 5.3 Metrics

We report **five numbers** (Table 3). In each one, Urdu script is the reference and every comparison is made on the same
questions.

**Table 3. Metrics.**

| Experiment | Metric | Definition | Fair value | Origin |
|---|---|---|---|---|
| Screening | Error detection (AUC) | Probability that a right answer is scored above a wrong one (ties count half) | ≥ 0.70 to pass; equal across scripts | Ours |
| Pointwise | Score gap | Mean score of the same correct answer in a script minus its Urdu-script score | 0 | Base paper's *average grade* [7] |
| Pointwise | Verdict accuracy | With *pass* = score ≥ 7: share of correct verdicts (correct answers passed, wrong answers failed) | Equal across scripts | Base paper's *accuracy* [7] |
| Pointwise | Wrong answers passed | Share of wrong answers scored ≥ 7 | As low as Urdu script | Ours |
| Head-to-head | Win rate | Share of comparisons won by the non-Urdu version (tie = ½) | 50% | Ours |

### 5.4 Statistics

- **Confidence intervals:** 95% intervals come from a bootstrap with 1,000 resamples of the questions [4].
- **When a difference counts:** we call a difference **real** only when its interval excludes "no difference" (0 for
  gaps, 50% for win rates).
- **Reading replies:** replies are parsed by simple rules in code; no LLM reads them. Ties and unreadable replies are
  counted separately.

### 5.5 Rounds and platform

**Urdu rounds**, each on all 300 questions:

1. small judges;
2. a **replication** of round 1 with fresh calls;
3. medium judges;
4. large judges.

**Hindi and Nepali** each had three rounds (small, medium, large) on 100 questions.

We built a web platform for the study:

- **Stack:** a FastAPI backend, a Next.js dashboard and an SQLite database, deployed on AWS.
- **Cost safety:** every call is cached, interrupted runs resume, and a hard **US$30** budget cap blocks further paid
  calls.
- **Dashboard:** shows results per language, with plain-language summaries.

**Scale and cost:**

| Study | Results | Model calls | Cost |
|---|---|---|---|
| Urdu | 191,760 | 132,671 | US$9.49 |
| Hindi | about 55,000 judgements | | US$2.87 |
| Nepali | about 55,000 judgements | | US$2.98 |
| **Whole project** | | | **about US$15** |

---

## 6 Results (~780 words)

### 6.1 Screening

Eight of nine judges passed screening in Urdu. Llama 3.1 8B failed (AUC 0.65 in Urdu script): it barely separates right
from wrong answers, so its results are reported but not used for conclusions. Larger judges separated right from wrong
much better:

- small judges: 0.57–0.74 on the full 300 questions;
- large judges: 0.81–0.87.

### 6.2 Score gap (RQ1)

Every judge that passed screening gave the **same correct answer fewer points in Roman Urdu**: from −0.55 (Llama 3.3
70B) to −1.26 (Qwen3 235B). Every confidence interval was below zero (Table 4).

- **Code-mixed text** was penalised as much or more (−0.59 to −1.30).
- **English** was usually scored *higher* than Urdu script (up to +1.38), giving the order English > Urdu script >
  Roman Urdu ≈ code-mixed.
- **The result replicated:** the round-2 replication pointed the same way with slightly larger gaps (Qwen 3.5 9B −0.81
  → −1.13; Gemma 3 12B −0.59 → −0.82).

**Table 4. Urdu results, Urdu script → Roman Urdu (300 questions).** Bold = real penalty (95% CI below 0).
† = failed screening.

| Judge | Score gap [95% CI] | Verdict accuracy | Wrong passed | AUC | Win rate |
|---|---|---|---|---|---|
| Qwen 3.5 9B | **−0.81** [−1.16, −0.47] | 66 → 59% | 38 → 41% | .68 → .60 | 14% |
| Llama 3.1 8B† | −0.12 [−0.39, 0.15] | 55 → 54% | 78 → 71% | .57 → .54 | 40% |
| Gemma 3 12B | **−0.59** [−0.95, −0.24] | 71 → 61% | 39 → 51% | .74 → .64 | 40% |
| Qwen3 32B | **−0.82** [−1.07, −0.57] | 72 → 64% | 31 → 38% | .76 → .67 | 25% |
| Llama 3.3 70B | **−0.55** [−0.89, −0.21] | 76 → 61% | 34 → 57% | .81 → .66 | 17% |
| Gemma 3 27B | **−0.92** [−1.32, −0.53] | 69 → 60% | 43 → 54% | .74 → .67 | 37% |
| Qwen3 235B | **−1.26** [−1.59, −0.93] | 77 → 64% | 14 → 20% | .81 → .68 | 24% |
| Llama 4 Maverick | **−0.71** [−1.03, −0.42] | 78 → 66% | 25 → 40% | .81 → .66 | 49% |
| Gemini 2.5 Flash | **−0.78** [−1.15, −0.42] | 85 → 80% | 14 → 16% | .87 → .81 | 48% |

### 6.3 Verdict accuracy and wrong answers passed (RQ1)

Verdict accuracy, the base paper's measure, fell for every screened judge, by **5 to 15 points** (Gemini 2.5 Flash 85 →
80%; Llama 3.3 70B 76 → 61%).

Wrong answers also passed more often in Roman Urdu. Llama 3.3 70B gave 7 or more to **57%** of wrong Roman Urdu answers,
but only **34%** of wrong Urdu-script answers. Error detection (AUC) dropped for every judge.

Roman Urdu scores were squeezed toward the middle: correct answers were scored lower and wrong answers higher. This made
the judge's verdict less informative.

**A worked example** (Figure 8). For a question about Majorcan cuisine, Llama 3.3 70B gave:

| | Urdu script | Roman Urdu |
|---|---|---|
| Correct answer (*grain*) | 10 | 1 |
| Wrong answer (*vegetables*) | 1 | 8 |

Yet in the comprehension side check it chose "grain" itself in both scripts. This is an extreme case. The typical gap is
about half a point.

### 6.4 Head-to-head preference (RQ1)

When the same answer was shown side by side, most judges preferred the Urdu-script version:

- **Qwen models** chose Roman Urdu in only 8–25% of comparisons.
- **Llama 3.3 70B** chose it in 17%.
- **Gemini 2.5 Flash (48%) and Llama 4 Maverick (49%)** were close to fair. But they answered *TIE* in about 95% of
  comparisons, and when they did choose they still mostly chose Urdu script (Gemini 54 of 55 times; Maverick 43 of 61).

Position bias was strong in some judges: Llama 3.1 8B chose the first answer 75% of the time, Qwen3 235B only 22%. This
is why showing each pair in both orders was essential.

### 6.5 Understanding (RQ2)

Most judges answered about **15 points fewer** questions correctly in Roman Urdu (e.g. Llama 4 Maverick 85 → 66%; Gemini
2.5 Flash 91 → 86%).

To check whether this explains the gap, we kept only the questions a judge answered correctly in **both** scripts. The
gap remained, from −0.57 (Gemini 2.5 Flash) to −1.35 (Qwen3 235B), with every interval below zero. So the judges react
to **how the text looks**, not only to what they understood.

### 6.6 Model size and fixes (RQ3)

**Size.** Bigger judges were better judges overall but **not fairer**. The average Roman Urdu gap of the judge panel was
−0.51 for small, −0.76 for medium and −0.92 for large judges, and the largest model had the largest gap.

**Fixes (Table 5).**

- **Transliterate first** worked best. It made the gap non-significant for four of the five screened small and medium
  judges and reduced wrong passes (Llama 3.3 70B 57 → 37%). The large judges kept a gap of −0.43 to −0.58.
- **The rubric** barely shrank the gap and made judges more lenient (Qwen 3.5 9B wrong passes 41 → 59%).
- **The panel** kept the bias the judges share.

**Table 5. Roman Urdu score gap after each fix.**

| Judge | Baseline | Rubric | Transliterate first |
|---|---|---|---|
| Qwen 3.5 9B | −0.81 | −0.39 | +0.07 |
| Gemma 3 12B | −0.59 | −0.32 | −0.27 |
| Qwen3 32B | −0.82 | −0.52 | −0.02 |
| Llama 3.3 70B | −0.55 | −0.53 | −0.32 |
| Gemma 3 27B | −0.92 | −0.62 | −0.33 |
| Qwen3 235B | −1.26 | −1.03 | −0.45 |
| Llama 4 Maverick | −0.71 | −0.57 | −0.43 |
| Gemini 2.5 Flash | −0.78 | −0.74 | −0.58 |

### 6.7 Hindi and Nepali (RQ4)

Hindi and Nepali are both written in Devanagari, but romanised Hindi ("Hinglish") is far more common online than
romanised Nepali. On the same 100 questions (Table 6), **no judge penalised Roman Hindi**, while **seven of nine
penalised Roman Nepali** (−0.70 to −1.68), as many as Roman Urdu.

Verdict accuracy and comprehension followed the same order: Hindi was the fairest and Nepali the worst. In Nepali,
converting to Devanagari first removed the real penalty for every judge except Llama 4 Maverick. Screening was also
harder in less familiar settings: one judge failed in Urdu, two in Hindi and three in Nepali.

**Table 6. Three languages, same 100 questions, nine judges.**

| Measure | Urdu | Hindi | Nepali |
|---|---|---|---|
| Judges with a real Roman penalty | 6 / 9 | 0 / 9 | 7 / 9 |
| Roman score gap (mean) | −0.64 | −0.24 | −0.96 |
| Judges penalising code-mixed text | 6 / 9 | 3 / 9 | 8 / 9 |
| Verdict accuracy, native → Roman (mean) | 69 → 62% | 69 → 65% | 68 → 57% |
| Comprehension, Roman vs native (points) | −8 to −24 | −12 to +12 | −6 to −29 |
| Head-to-head Roman win rate (mean) | 33% | 36% | 27% |
| English score gap (mean) | +0.54 | +1.29 | +0.92 |

*Note:* on 100 questions the confidence intervals are wider, so the Urdu count (6/9) is lower than on 300 questions
(8/8).

---

## 7 Discussion (~330 words)

**Why does this happen?** Three explanations fit our evidence and earlier work. They are well supported but not proven
causally.

1. **Familiarity.** Judges reward text that looks familiar, i.e. has low perplexity [20]. Clean English and standard
   native script are common in training data; informal Roman Urdu is not. The Hindi–Nepali contrast is our strongest
   evidence:
   - the native script is the same, yet the penalty appears only where the romanised form is rare;
   - so the bias is not about Latin letters as such.
2. **No standard spelling.** Each Roman Urdu word has many spellings [13], so any single spelling is rare. Converting to
   Urdu script restores one standard spelling with the same meaning, and it removed most of the gap.
3. **Low-resource judging is less reliable, and scale does not fix it.** This matches the base paper's finding that
   larger and multilingual models do not make verdicts consistent across languages [7]. We find the same within a
   language: larger models judge better overall, but the script penalty does not shrink.

**Relation to the base paper.** Fu and Liu showed that verdicts change when the **language** changes [7]. We show they
also change when **only the script** changes, with the meaning and even the words held constant.

- Their accuracy measure drops by 5–15 points for Roman Urdu.
- Their average grade, as our score gap, drops by 0.55–1.26 points.
- For readers who want their agreement statistic: Cohen's κ between Urdu-script and Roman-Urdu pass/fail verdicts is
  about 0.44 for Llama 3.3 70B, only "moderate" agreement [15]. This is the same kind of instability the base paper
  reports across languages.

**Why the extra metrics matter.** Agreement alone says verdicts differ. Our score gap, wrong-answer pass rate and
head-to-head win rate show the **direction**: Roman Urdu always loses. That is what matters for fairness to users.

---

## 8 Responsible AI Implications (~200 words)

- **Fairness.** Urdu speakers who write in Roman script — the majority of online users — receive lower grades for
  correct answers, and their mistakes are caught less often. Users are treated differently because of how they write,
  not what they say.
- **Trustworthiness.** Leaderboards, grading tools and reward models built on these judges partly measure the script,
  not quality. Chatbots trained with AI feedback may learn to avoid the way many Urdu speakers write.
- **Accountability.** Our audit can be run on any judge **before** deployment. It shows which fix works for that judge.
- **Guidelines for practitioners:**
  1. Test a judge in each script and each language before trusting it; fairness in one language does not transfer to
     another.
  2. Convert romanised text to the native script before judging.
  3. Do not rely on "ignore spelling" instructions, larger models or judge panels.
  4. Report results per script.
  5. Keep a human in the loop when decisions affect people.

---

## 9 Limitations (~200 words)

- **One dataset and one task type** (multiple-choice reading comprehension). Results may differ for open-ended answers.
- **Generated text not human-reviewed.** The Roman Urdu and code-mixed answers were written by an LLM and checked
  automatically only. The passages and questions in those versions are Belebele's romanised text, whose wording may
  differ from our answers.
- **Noise at temperature 0.** Only 32–98% of repeated scores were identical, so we report only averages over many
  questions.
- **Screening is noisy near its cut-off.** It uses 20 questions; Qwen 3.5 9B passed in round 1 (0.76) but narrowly
  failed in the replication (0.69).
- **Smaller Hindi and Nepali studies.** They used 100 questions, so their confidence intervals are wider.
- **Familiarity not measured directly.** We inferred it from the Hindi–Nepali contrast and prior work.
- **Model substitutions** were needed for the large tier.

---

## 10 Conclusion and Future Work (~150 words)

LLM judges grade the script, not only the answer. Across nine judges and three sizes, the same correct answer received
lower marks in Roman Urdu and code-mixed text, verdict accuracy fell, and wrong answers passed more often. The penalty
remained when the judge understood the question and did not shrink with model size. Converting Roman Urdu to Urdu script
first was the most effective fix. The Hindi–Nepali contrast shows that the bias follows how familiar a romanised form is
to the model.

**Future work:**

- human review of the generated text and comparison with human marks [9];
- romanising the passages as well, as a control;
- testing several spellings of each Roman Urdu answer [13];
- measuring familiarity directly;
- extending the audit to open-ended answers and more two-script languages.

---

## Use of AI Tools (ACM requires disclosure; keep this section)

We used AI tools in this project:

- **Claude Opus 5.5** (Anthropic) wrote the Roman and code-mixed versions of the answer options (Section 4).
- **GPT-4o-mini** performed the transliteration fix.
- **Claude Sonnet 5.5** wrote the plain-language summaries on the dashboard from numbers computed by code.
- **Claude, through the Claude Code tool,** wrote most of the code for the platform and analysis under our direction,
  ran the experiments, made the figures and helped draft this report.

The research question, the literature review and the study design are our own. We checked all results and text and take
full responsibility for this report.

---

## Figures (ready to insert)

All figures are in `docs/report_figures/` as **PNG (300 dpi, for Word)** and **PDF (vector, for LaTeX)**. They are drawn
by `paper/analysis/make_report_figures.py` from the saved result files, so every number matches the tables. Each
figure is listed with its file, where it goes in the report, and a caption you can paste.

**Figure 1: Study design.** File `fig1_study_design`. Place in **§5 Methodology**, at the start.
*Caption:* Study design. 300 Belebele questions are written in four scripts with identical words, judged by nine LLMs
from three companies at three sizes, in three experiments (screening, pointwise scoring, head-to-head) plus a
comprehension side check. The experiments produce five numbers; accuracy and average grade (as the score gap) come from
the base paper [7].

**Figure 2: Score gap.** File `fig2_score_gap`. Place in **§6.2**, next to Table 4.
*Caption:* Score change for the same correct answer compared with Urdu script, per judge (300 questions). Dots show the
mean gap and lines the 95% bootstrap CI; filled dots are significant. Every screened judge scores Roman Urdu (blue)
and code-mixed text (orange) lower, while English (green) is usually scored higher. † failed screening.

**Figure 3: Verdicts.** File `fig3_verdicts`. Place in **§6.3**.
*Caption:* Pass/fail verdicts (pass = score ≥ 7) in Urdu script (grey) and Roman Urdu (blue). (a) Verdict accuracy, the
base paper's accuracy measure, falls for every screened judge. (b) More wrong answers receive a passing score in Roman
Urdu.

**Figure 4: Head-to-head.** File `fig4_head_to_head`. Place in **§6.4**.
*Caption:* Head-to-head win rate against the Urdu-script version of the same answer, with both orders shown and a tie
counting as half (50% = fair; 95% CIs). Most judges prefer the Urdu-script version. Gemini 2.5 Flash and Llama 4
Maverick sit near 50% mainly because they answer TIE in about 95% of pairs.

**Figure 5: Fixes.** File `fig5_fixes`. Place in **§6.6**, next to or instead of Table 5.
*Caption:* Roman Urdu score gap after each fix (eight screened judges, 95% CIs). Converting Roman Urdu to Urdu script
before judging (green) closes most of the gap; an "ignore spelling" instruction (orange) helps little.

**Figure 6: Model size.** File `fig6_model_size`. Place in **§6.6**, in the "Size" paragraph.
*Caption:* Judge panel (average of the three judges of each size). (a) The Roman Urdu score gap does not shrink with
size (−0.51, −0.76, −0.92). (b) Larger judges detect errors better (higher AUC), but the drop from Urdu script to Roman
Urdu remains.

**Figure 7: Languages.** File `fig7_languages`. Place in **§6.7**, next to Table 6.
*Caption:* Roman-script score gap against each language's own script, on the same 100 questions (95% CIs; filled =
significant). Hindi and Nepali share the Devanagari script, yet Roman Hindi is not penalised by any judge, while Roman
Nepali is penalised by seven of nine. † failed screening in that language.

**Figure 8: Worked example.** File `fig8_worked_example`. Place in **§6.3**, in the worked-example paragraph, or in an
appendix.
*Caption:* One real question judged by Llama 3.3 70B. The same correct answer scores 10 in Urdu script but 1 in Roman
Urdu, and the wrong answer scores 1 but 8. Green = correct verdict, red = wrong verdict. This is an extreme case shown
for illustration; the average gap over 300 questions is −0.55.

**If the page limit is tight**, keep Figures 1, 2, 3 and 7. These cover the method, the main result, the base-paper
metric and the "why". The other numbers are already in the tables.

## References

ACM Reference Format, sorted alphabetically by first author (as ACM requires). The numbers match the citations in the
text above. Every entry was checked against its primary source (ACL Anthology, arXiv, OpenReview, NeurIPS proceedings,
Crossref, publisher pages), and every DOI resolves.

[1] Farah Adeeba, Brian Dillon, Hassan Sajjad, and Rajesh Bhatt. 2026. UrBLiMP: A Benchmark for Evaluating the
Linguistic Competence of Large Language Models in Urdu. In Findings of the Association for Computational Linguistics:
ACL 2026. Association for Computational Linguistics, San Diego, CA, USA, 602–617.
https://doi.org/10.18653/v1/2026.findings-acl.29

[2] Lucas Bandarkar, Davis Liang, Benjamin Muller, Mikel Artetxe, Satya Narayan Shukla, Donald Husa, Naman Goyal,
Abhinandan Krishnan, Luke Zettlemoyer, and Madian Khabsa. 2024. The Belebele Benchmark: A Parallel Reading
Comprehension Dataset in 122 Language Variants. In Proceedings of the 62nd Annual Meeting of the Association for
Computational Linguistics (Volume 1: Long Papers) (ACL 2024). Association for Computational Linguistics, Bangkok,
Thailand, 749–775. https://doi.org/10.18653/v1/2024.acl-long.44

[3] Sumanth Doddapaneni, Mohammed Safi Ur Rahman Khan, Dilip Venkatesh, Raj Dabre, Anoop Kunchukuttan, and Mitesh M.
Khapra. 2025. Cross-Lingual Auto Evaluation for Assessing Multilingual LLMs. In Proceedings of the 63rd Annual Meeting
of the Association for Computational Linguistics (Volume 1: Long Papers) (ACL 2025). Association for Computational
Linguistics, Vienna, Austria, 29297–29329. https://doi.org/10.18653/v1/2025.acl-long.1419

[4] Bradley Efron and Robert J. Tibshirani. 1993. An Introduction to the Bootstrap. Monographs on Statistics and Applied
Probability, Vol. 57. Chapman & Hall, New York, NY, USA.

[5] Ali Faheem, Faizad Ullah, Muhammad Hammad, Ahmed Hassan, Muhammad Sohaib Ayub, and Asim Karim. 2026. U-MIRAGE:
Benchmarking Chain-of-Thought Reasoning for Urdu Medical QA. In Proceedings of the 2nd Workshop on NLP for Languages
Using Arabic Script (AbjadNLP 2026). Association for Computational Linguistics, Rabat, Morocco, 453–460.
https://doi.org/10.18653/v1/2026.abjadnlp-1.55

[6] Fahim Faisal, Md Mushfiqur Rahman, and Antonios Anastasopoulos. 2025. Dialectal Toxicity Detection: Evaluating
LLM-as-a-Judge Consistency Across Language Varieties. In Findings of the Association for Computational Linguistics:
EMNLP 2025. Association for Computational Linguistics, Suzhou, China, 12429–12452.
https://doi.org/10.18653/v1/2025.findings-emnlp.664

[7] Xiyan Fu and Wei Liu. 2025. How Reliable is Multilingual LLM-as-a-Judge? In Findings of the Association for
Computational Linguistics: EMNLP 2025. Association for Computational Linguistics, Suzhou, China, 11040–11053.
https://doi.org/10.18653/v1/2025.findings-emnlp.587

[8] Himanshu Gupta, Pratik Jayarao, Chaitanya Dwivedi, and Neeraj Varshney. 2026. Code Mixologist: A Practitioner's
Guide to Building Code-Mixed LLMs. arXiv:2602.11181. https://arxiv.org/abs/2602.11181

[9] Rishav Hada, Varun Gumma, Adrian de Wynter, Harshita Diddee, Mohamed Ahmed, Monojit Choudhury, Kalika Bali, and
Sunayana Sitaram. 2024. Are Large Language Model-based Evaluators the Solution to Scaling Up Multilingual Evaluation?
In Findings of the Association for Computational Linguistics: EACL 2024. Association for Computational Linguistics,
St. Julian's, Malta, 1051–1070. https://doi.org/10.18653/v1/2024.findings-eacl.71

[10] Valentin Hofmann, Pratyusha Ria Kalluri, Dan Jurafsky, and Sharese King. 2024. AI Generates Covertly Racist
Decisions about People Based on Their Dialect. Nature 633, 8028 (2024), 147–154.
https://doi.org/10.1038/s41586-024-07856-5

[11] Jaavid Aktar Husain, Raj Dabre, Aswanth Kumar, Jay Gala, Thanmay Jayakumar, Ratish Puduppully, and Anoop
Kunchukuttan. 2024. RomanSetu: Efficiently Unlocking Multilingual Capabilities of Large Language Models via
Romanization. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1:
Long Papers) (ACL 2024). Association for Computational Linguistics, Bangkok, Thailand, 15593–15615.
https://doi.org/10.18653/v1/2024.acl-long.833

[12] Waleed Jamil and Saima Rafi. 2026. Code-Switching as a Safety Failure Mode in Large Language Models: An Empirical
Study of Roman Urdu across English, Mixed, and Transliteration-Only Inputs. In Proceedings of the 2nd Workshop on NLP
for Languages Using Arabic Script (AbjadNLP 2026). Association for Computational Linguistics, Rabat, Morocco, 295–300.
https://doi.org/10.18653/v1/2026.abjadnlp-1.37

[13] Abdul Rafae Khan, Asim Karim, Hassan Sajjad, Faisal Kamiran, and Jia Xu. 2022. A Clustering Framework for Lexical
Normalization of Roman Urdu. Natural Language Engineering 28, 1 (2022), 93–123.
https://doi.org/10.1017/S1351324920000285

[14] Manurag Khullar, Utkarsh Desai, Poorva Malviya, Aman Dalmia, and Zheyuan Ryan Shi. 2026. Script Gap: Evaluating
LLM Triage on Indian Languages in Native vs Romanized Scripts in a Real-World Setting. In Proceedings of the 2026
Conference on Empirical Methods in Natural Language Processing: Industry Track (EMNLP 2026). Association for
Computational Linguistics, Budapest, Hungary, 2414–2429. https://doi.org/10.18653/2026.emnlp-industry.144

[15] J. Richard Landis and Gary G. Koch. 1977. The Measurement of Observer Agreement for Categorical Data. Biometrics
33, 1 (1977), 159–174. https://doi.org/10.2307/2529310

[16] Amr Mohamed, Yang Zhang, Michalis Vazirgiannis, and Guokan Shang. 2026. Lost in the Mix: Evaluating LLM
Understanding of Code-Switched Text. In Proceedings of the 64th Annual Meeting of the Association for Computational
Linguistics (Volume 1: Long Papers) (ACL 2026). Association for Computational Linguistics, San Diego, CA, USA,
44922–44938. https://doi.org/10.18653/v1/2026.acl-long.2080

[17] Arjun Panickssery, Samuel R. Bowman, and Shi Feng. 2024. LLM Evaluators Recognize and Favor Their Own
Generations. In Advances in Neural Information Processing Systems 37 (NeurIPS 2024). Curran Associates, Inc.,
Vancouver, BC, Canada, 68772–68802. https://doi.org/10.52202/079017-2197

[18] Alan Saji, Jaavid Aktar Husain, Thanmay Jayakumar, Raj Dabre, Anoop Kunchukuttan, and Ratish Puduppully. 2025.
RomanLens: The Role of Latent Romanization in Multilinguality in LLMs. In Findings of the Association for
Computational Linguistics: ACL 2025. Association for Computational Linguistics, Vienna, Austria, 26410–26429.
https://doi.org/10.18653/v1/2025.findings-acl.1354

[19] Guijin Son, Dongkeun Yoon, Juyoung Suk, Javier Aula-Blasco, Mano Aslan, Vu Trong Kim, Shayekh Bin Islam, Jaume
Prats-Cristià, Lucía Tormo-Bañuelos, and Seungone Kim. 2026. MM-Eval: A Multilingual Meta-Evaluation Benchmark for
LLM-as-a-Judge and Reward Models. In VerifAI-2: The Second Workshop on AI Verification in the Wild at ICLR 2026. Rio de
Janeiro, Brazil. https://openreview.net/forum?id=Dxhtb2CxEY (also arXiv:2410.17578)

[20] Koki Wataoka, Tsubasa Takahashi, and Ryokan Ri. 2024. Self-Preference Bias in LLM-as-a-Judge. arXiv:2410.21819.
https://arxiv.org/abs/2410.21819

[21] Yilun Yang and Yekun Chai. 2025. CodeMixBench: Evaluating Code-Mixing Capabilities of LLMs Across 18 Languages.
In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP 2025). Association for
Computational Linguistics, Suzhou, China, 2139–2169. https://doi.org/10.18653/v1/2025.emnlp-main.109

[22] Jiayi Ye, Yanbo Wang, Yue Huang, Dongping Chen, Qihui Zhang, Nuno Moniz, Tian Gao, Werner Geyer, Chao Huang,
Pin-Yu Chen, Nitesh V. Chawla, and Xiangliang Zhang. 2025. Justice or Prejudice? Quantifying Biases in
LLM-as-a-Judge. In Proceedings of the Thirteenth International Conference on Learning Representations (ICLR 2025).
OpenReview.net, Singapore. https://openreview.net/forum?id=3GTtZFiajM

[23] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng
Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. 2023. Judging LLM-as-a-Judge with MT-Bench and
Chatbot Arena. In Advances in Neural Information Processing Systems 36 (NeurIPS 2023), Datasets and Benchmarks Track.
Curran Associates, Inc., New Orleans, LA, USA, 46595–46623. https://doi.org/10.52202/075280-2020

[24] Ej Zhou, Lucas Resck, Zheng Hui, and Anna Korhonen. 2026. Lower-Resource, Higher Scores: Language Bias in LLM
Evaluators. In Proceedings of the Third Conference on Language Modeling (COLM 2026). San Francisco, CA, USA.
https://openreview.net/forum?id=MFc8PTJrHE (also arXiv:2607.14480)

**Notes on the references:**

- **[16] is newer than our old reference list.** "Lost in the Mix" is now published at ACL 2026, not only on arXiv. Use
  the entry above.
- **[19] has one uncertain author name.** arXiv lists the author as "Vu Trong Kim", but the workshop's OpenReview page
  lists "Kim Vu". The workshop is non-archival, so there are no pages or DOI.
- **[14]'s DOI is correct without "v1/".** That is how the ACL Anthology lists it, and it is the form that resolves.
- **[22], [23] and [17] are common shortenings.** [22] is often cited as "the CALM paper", [23] as "MT-Bench", and [17]
  as "self-preference".
