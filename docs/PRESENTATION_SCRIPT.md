# Presentation script — "Is the AI judge fair to Roman Urdu?"

This script is for `Group10 - Full Project Presentation.pptx` (18 slides, about 25 minutes). **Bold** marks words to
stress.

- **Times** are a guide. The five team members can take three or four slides each.
- **Slides 4–11** walk through one test item, what the judge sees, and each experiment, each with a small worked
  example and the real numbers.
- **If time is short,** skip slide 14. Its numbers are already on slides 8–11.

Every number is explained in `METRICS_EXPLAINED.md` and `RESULTS_EXPLAINED.md`.

---

## Slide 1 · What we did (~1.5 min)

> Good morning. We are Group 10, and our question is simple: **is the AI judge fair to Roman Urdu?**
>
> Today, large language models are used as **judges**. They grade students' answers, rank chatbot replies, and their
> scores are used to train other AI models. So their verdicts matter.
>
> At the same time, most Urdu online is not written in Urdu script. People type it in **Roman script** — "aap kaise
> hain" — and very often mix in English words.
>
> Earlier research compared *different languages*, or measured how accurate models are. But nobody had checked whether
> an AI judge treats **the same language differently depending on the script it is written in**.
>
> So our approach was a controlled test: we showed AI judges **the exact same answer** in Urdu script, Roman Urdu,
> English and code-mixed text. Because only the script changes, **any change in the score comes from the script**.

## Slide 2 · Base paper (~1.5 min)

> Our base paper is **Fu and Liu, "How Reliable is Multilingual LLM-as-a-Judge?"**, Findings of **EMNLP 2025**.
>
> They gave the **same content in 25 languages** to five judges, across five tasks, and asked: **does the verdict stay
> the same?** Their answer: verdicts often **change with the language**, most of all for low-resource languages, and
> bigger models do not fix it.
>
> They measured **accuracy** — how many verdicts are right — and the **average grade** given to correct answers, plus
> an agreement score.
>
> We take this one step further. They change the **language**; we change only the **script** of one language. From
> their paper we use the two simplest measures, **accuracy** and **average grade** — shown as a score gap — and we add
> three simple checks: **screening**, **wrong answers passed** and **head-to-head**.

## Slide 3 · How we did it (~1.5 min)

> We took **300 reading-comprehension questions** from Belebele, a benchmark from Meta that has the same passages and
> questions in many languages. Each question exists in four versions — for example "two kilos of apples" in Urdu
> script, in Roman Urdu as *do kilo seb*, in English, and code-mixed as *do kilo apples*.
>
> One problem: Belebele's own Roman Urdu answers were often **reworded**, not just transliterated — about half of the
> answer options. That would change the content, so we created faithful, **word-by-word** Roman Urdu and code-mixed
> versions. For each question the judge sees one correct and one wrong answer.
>
> We tested **nine judges** from **three companies** — Alibaba's Qwen, Meta's Llama and Google's Gemma and Gemini — at
> **three sizes**, small, medium and large, plus a replication round with fresh calls.
>
> Each judge went through **three experiments**: **screening**, **scoring** each answer from 1 to 10, and
> **head-to-head** comparisons in both orders. There is also a **comprehension** side check, where it answers the
> question itself. We ran four rounds: small, a replication of small with fresh calls, medium and large. Then we ran
> Hindi and Nepali, and we tried **three fixes**. The next slides show each of these step by step.
>
> Every difference is tested with 95 percent confidence intervals, so we only call something a difference when it is
> **not just chance**.

## Slide 4 · One test item (~1.5 min)

> Before the metrics, here is **exactly what one test item looks like**. Belebele gives a short **passage** of about
> 80 words, **one question** and **four options**, one of them correct.
>
> This one is about Majorcan food. The passage says it is based on bread, vegetables and meat, and asks which of these
> is **not** a main staple. The correct answer is option 3, **grain**. From the three wrong options we keep **one fixed
> wrong answer**, here **vegetables**.
>
> Belebele has the passage and question in Urdu script, Roman Urdu and English. We write the answers in each script
> with **exactly the same words**: *anaaj* and *sabziyan* in Roman Urdu. That gives 300 items, two answers each, in
> four scripts, so every judge scores **2,400 answers**.

## Slide 5 · What the judge sees (~1.5 min)

> This is literally what the judge receives. There are three kinds of question.
>
> **Pointwise**: the passage, the question and **one answer**, here the Roman Urdu *anaaj*, with the instruction
> "rate it from 1 to 10, reply with only the number". Llama 3.3 70B replied **1**; the same answer in Urdu script got
> **10**.
>
> **Head-to-head**: the **same answer twice**, once in Urdu script and once in Roman Urdu; the judge picks A, B or TIE.
> Then we **swap** A and B and ask again.
>
> **Comprehension**, a side check: the judge answers the question **itself**. It picked **3, grain**, in both
> scripts, so it understood the Roman text.
>
> Everything runs at **temperature zero**, and the replies are read by **code**, not by another AI.

## Slide 6 · Our metrics (~1 min)

> We ran **three experiments**, and each gives one or two simple numbers. Think of the judge as a **teacher**.
>
> **Screening** is the entry test: can this teacher tell right from wrong at all? We pick a right and a wrong answer
> and check that the right one scores higher. That is **AUC** — 1 is perfect, 0.5 is guessing — and a judge needs
> **0.70** to pass.
>
> **Pointwise**: the teacher marks one answer from 1 to 10. We take three numbers from it. The **score gap**: same
> correct answer, Roman score minus Urdu score; fair is **zero** — this is the base paper's average grade. **Verdict
> accuracy**, also from the base paper: 7 or more is a pass; how many pass/fail decisions are right. And **wrong answers
> passed**: how many mistakes still get 7 or more.
>
> **Head-to-head**: two identical answers side by side, in both orders; a fair teacher picks each **half the time**.
>
> And as a side check, the judge also answers each question itself, so we know whether it can **read** the script.
>
> The next five slides take these one at a time, each with a small worked example and the real numbers.

## Slide 7 · Experiment 1 · Screening (~1 min)

> Experiment one is **screening**, an entry test. Before we trust a judge, it scores right and wrong answers for 20
> questions, in Urdu script and English.
>
> The number is **AUC**: how often a right answer scores **higher** than a wrong one. Here is a small example. Right
> answers got 9, 8 and 6; wrong answers got 2, 7 and 3. Of the nine right-versus-wrong pairs, the right one wins
> **eight**, so AUC is 8 out of 9, **0.89**. A coin toss gives 0.5, and we need **0.70** in both scripts.
>
> **Eight of nine** judges pass. Llama 3.1 8B fails at 0.65, so from here on its numbers are **greyed out**.

## Slide 8 · Experiment 2 · Pointwise: score gap (~1.5 min)

> Experiment two is **pointwise**. The judge scores each answer **alone**, from 1 to 10.
>
> The **score gap** is the Roman Urdu score minus the Urdu-script score for the **same correct answer**. In the small
> example, three questions give gaps of minus 1, 0 and minus 1, an average of **minus 0.67**. We do this over all 300
> questions.
>
> To check it isn't luck, we **re-draw** the questions a thousand times. If the middle 95 percent stays below zero, the
> gap is **real**.
>
> Result: **all eight** screened judges are below zero, from **minus 0.55** for Llama 3.3 70B to **minus 1.26** for
> Qwen3 235B. Code-mixed text loses just as much, and **English** usually scores **higher** than Urdu script.

## Slide 9 · Experiment 2 · Pointwise: pass/fail verdicts (~1.5 min)

> From the same scores we take **pass/fail verdicts**: 7 or more is a pass. A correct answer should pass and a wrong
> answer should fail; the other two outcomes are **mistakes**.
>
> **Verdict accuracy**, which is the base paper's accuracy, is the share of the 600 answers where the decision is
> right. **Wrong answers passed** is how many of the 300 wrong answers still get 7 or more.
>
> In our Majorcan item, Llama 3.3 70B got **both** decisions right in Urdu script and **both wrong** in Roman Urdu.
>
> Over all questions, verdict accuracy drops by **5 to 15 points** in Roman Urdu for every screened judge; Llama 3.3
> 70B goes from 76 to 61 percent. Llama 3.3 70B also passes **57 percent** of wrong Roman Urdu answers, against **34**
> in Urdu script.

## Slide 10 · Experiment 3 · Head-to-head (~1.5 min)

> Experiment three is **head-to-head**. The judge sees the **same answer twice**, in Urdu script and in Roman Urdu,
> and says which is better, or tie. Then we **swap** the positions and ask again, because some judges simply prefer
> whatever comes **first**: Llama 3.1 8B picks the first answer 75 percent of the time.
>
> The **win rate** is how often the Roman version wins, with a tie counting half; a fair judge gets **50 percent**. In
> the Majorcan item the judge said tie, then Urdu, so Roman's share is 25 percent.
>
> Result: Qwen 3.5 9B picks Roman Urdu only **14 percent** of the time, Llama 3.3 70B **17**. Gemini and Maverick are
> near 50, but only because they say **tie about 95 percent** of the time; when they do choose, they choose **Urdu
> script**.

## Slide 11 · Side check · Comprehension (~1 min)

> A fair question: maybe the judge just **can't read** Roman Urdu. So the judge also answers every question itself.
> Most judges are about **15 points** less accurate in Roman Urdu; Maverick, for example, gets 85 versus 66 percent.
>
> Then comes the key check. We keep only the questions the judge answered **correctly in both scripts**, where it
> clearly understood, and measure the score gap again. It **stays**: from minus 0.57 for Gemini to minus 1.35 for
> Qwen3 235B. In the Majorcan item, it picked grain itself in both scripts and **still** scored the Roman answer 1.
>
> So it is **not just misreading**: the judge reacts to **how the text looks**.

## Slide 12 · One real example, every metric (~1.5 min)

> Let's put it all together on the **Majorcan question** we have been following.
>
> Llama 3.3 70B gave the correct answer **10** in Urdu script — and **1** in Roman Urdu. It gave the wrong answer **1**
> in Urdu script — and **8** in Roman Urdu, a **pass**.
>
> Now the metrics. **Score gap**: 1 minus 10, minus 9 for this question; over 300 questions, minus 0.55. **Verdict
> accuracy**: in Urdu both pass/fail decisions are right; in Roman both are wrong. **Wrong answer passed**: only in
> Roman. **Error detection**: Urdu puts the right answer on top, Roman reverses it. **Head-to-head**: a tie, then Urdu —
> Roman gets 25%.
>
> And the key point: as a side check, the judge picked **grain itself, in both scripts**. It **understood** the Roman
> text — and still marked it the wrong way round. This is an extreme case, chosen to explain the method; on average the
> gap is about half a point.

## Slide 13 · Results (~1.5 min)

> Here is the main result. Each group of bars is one judge. The bars show how much the **same correct answer** gains
> or loses compared with Urdu script.
>
> The purple and pink bars — Roman Urdu and code-mixed — go **down for every judge**. The same correct answer loses
> between **half a point and 1.3 points out of ten**, just because it is written in Latin letters. And every one of
> these differences is statistically real. The green bars show English is usually scored **higher**.
>
> You might think the judge simply doesn't understand Roman Urdu. Partly true — judges understand Roman Urdu about
> **15 points worse**. But even on questions the judge clearly understood in **both** scripts, the penalty **stays**.
> So it is reacting to **how the text looks**, not only to what it means.
>
> It is also worse for catching mistakes: **wrong** Roman Urdu answers get passing scores more often. For example,
> Llama 3.3 70B passed 57 percent of wrong Roman Urdu answers, against 34 percent in Urdu script.
>
> And finally — **bigger is not fairer**. Larger models are much better judges overall, but the Roman Urdu penalty
> did not shrink. The average of the large judges actually had the **largest** penalty.

## Slide 14 · Urdu results in numbers (~1.5 min)

> Here are the actual numbers, 300 questions. Read each cell as **Urdu script, arrow, Roman Urdu**.
>
> **Score gap**: all eight judges that passed screening score the same correct answer **0.55 to 1.26 points lower** in
> Roman Urdu, and every confidence interval is below zero — none of it is chance.
>
> **Verdict accuracy**, the base paper's measure, drops by **5 to 15 points** — Llama 3.3 70B goes from 76 to 61 percent.
>
> **Wrong answers pass more**: Llama 3.3 70B passes **57%** of wrong Roman Urdu answers against **34%** in Urdu
> script, and **error detection** drops for every judge.
>
> **Head-to-head**, four judges pick the Roman version only **14 to 25%** of the time, where 50 would be fair; Gemini
> and Maverick are close to fair.
>
> Llama 3.1 8B failed screening, so its row is greyed out.

## Slide 15 · More languages (~1.5 min)

> At this point we wanted to know **why**. Is it about Latin letters? About Urdu? So we ran the same test in two more
> languages, **Hindi and Nepali**, on the same 100 questions with the same nine judges.
>
> Hindi and Nepali are both written in **Devanagari** — the same script. The difference is that Roman Hindi, or
> "Hinglish", is **everywhere** online, while Roman Nepali — like Roman Urdu — is much rarer.
>
> The result was the opposite for the two. **No judge** clearly penalised Roman Hindi. But **seven of nine** penalised
> Roman Nepali — as many as for Roman Urdu. You can see it in the chart: the pink Hindi bars stay near zero, the orange
> Nepali bars drop as far as Urdu's, or further.
>
> Understanding follows the same pattern: Roman Hindi is understood about as well as Hindi script, but Roman Nepali
> loses up to 29 points.
>
> So it is **not the script** and not Latin letters as such. The bias follows **how familiar** the written form is to
> the model. One thing held in all three languages: when shown both versions side by side, most judges still prefer the
> native script.

## Slide 16 · Languages and fixes in numbers (~1.5 min)

> Left, the three languages on the **same 100 questions**. Roman penalty: **6 of 9** judges in Urdu, **0 of 9** in Hindi,
> **7 of 9** in Nepali. **Verdict accuracy** follows the same order: Hindi loses 4 points in Roman, Urdu 7, Nepali 11.
> Comprehension too: Roman Hindi about the same as Hindi script; Roman Nepali up to **29 points** lower.
>
> Right, the three fixes on Urdu. **Converting to Urdu script first** shrinks the gap most — Qwen3 32B from −0.82 to
> **−0.02** — and cuts wrong passes, Llama 3.3 70B from 57% to **37%**. "**Ignore spelling**" barely moves the gap and
> makes judges more lenient: wrong passes go **up** to 67%. The **panel** keeps the shared bias: −0.51, −0.76 and −0.92 by
> size.

## Slide 17 · Impact (~1.5 min)

> Why does this matter for responsible AI?
>
> **Fairness**: people who write in Roman script get lower grades for correct answers, and their mistakes are caught
> less often.
>
> **Trust**: any leaderboard, grading tool or reward model built on these judges is partly measuring the **script**,
> not the quality.
>
> **Responsibility**: our audit can be run on any judge **before** it is used, and it tells you which fix works.
>
> On fixes: the best one was simply **converting Roman Urdu to Urdu script before judging** — it removed most of the
> gap for small and medium judges. Telling the judge to "ignore spelling" mostly made it more lenient, and averaging
> several judges just keeps the bias they share.
>
> And because Hindi and Nepali behaved so differently, a judge has to be tested **for each language** it is used for.

## Slide 18 · Conclusion (~1 min)

> To conclude: **LLM judges grade the script, not only the answer.** Across nine judges and three sizes, the same
> correct answer is scored lower in Roman Urdu and code-mixed text, and errors in them are caught less often. Hindi
> versus Nepali shows the bias follows how familiar the written form is to the model.
>
> Our limitations: one dataset and one task type; the Roman versions of the answers were generated by a model and
> checked automatically, not by people; and Hindi and Nepali used 100 questions.
>
> Next, we would transliterate the passages too as a control, add a human check, measure familiarity directly, and
> test open-ended answers and more languages.
>
> **Thank you — we're happy to take questions.**

---

## Likely questions — short answers

**Why didn't you use Belebele's own Roman Urdu?**
About half of its answer options were reworded, not just transliterated, so the content would change. We needed only
the script to change.

**Who wrote the Roman Urdu and code-mixed answers? Were they checked?**
Claude Opus 5.5 wrote word-by-word versions; we checked them automatically (four options each, no Urdu script left, no
change in word count). There was no human review — that is a limitation we state.

**How do you know the differences are not just random?**
Every comparison uses the same questions in both scripts and a 95% bootstrap confidence interval. We only call a
difference real when the interval excludes zero. The replication round with fresh calls pointed the same way.

**Isn't it just that the model doesn't understand Roman Urdu?**
Partly, but the penalty remains on questions the judge answered correctly in both scripts — so it also reacts to how the
text looks.

**Could it be the order the answers were shown in?**
No — every head-to-head comparison was run in both orders, which cancels position bias.

**Which judge was the fairest?**
Head-to-head, Gemini 2.5 Flash and Llama 4 Maverick were close to fair (about 48–49%). For scores, every capable judge
still penalised Roman Urdu.

**What is your base paper and how is your work different?**
Fu & Liu, "How Reliable is Multilingual LLM-as-a-Judge?", Findings of EMNLP 2025. They vary the language (25 languages);
we vary only the script of one language. We use their accuracy and average grade (as a score gap), and add screening,
wrong answers passed and head-to-head.

**Their main measure is kappa — why don't you show it?**
Kappa tells you whether verdicts agree, after removing lucky agreement. We kept the paper's two simpler measures because
they also show who loses and by how much. We did compute kappa from the same scores: about 0.44 for Urdu vs Roman Urdu,
only "moderate" agreement — the same kind of instability they found across languages.

**Why is 7 the pass mark?**
A common "pass/good" cut-off on a 1–10 scale, and the threshold the platform used from the start.

**Why Hindi and Nepali?**
They share the same script (Devanagari) but differ in how common their Roman form is online. That lets us separate
"the script" from "familiarity".

**How much did it cost?**
About 15 US dollars of API credit for all three languages, with a hard $30 budget cap built into the platform.

**What should a company using an AI judge do?**
Test it on each script and each language first, convert romanised text to the native script before judging, and keep a
human in the loop for decisions that affect people.
