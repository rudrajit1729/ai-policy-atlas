# Paper spine: what US universities ask of instructors about generative AI (TOCE)

Draft structure, modeled on the AI Dev Guidelines paper (`AI-Dev-Guidelines/paper/sec/`): an overview that the reader can hold in one figure, then one subsection per row of that figure, each with its own table and two to four bold run-in findings. Every number below comes from `v2/site/data/roles.json` after the verification pass (D85); every quote is original wording from the source document. Placeholders are marked [TODO].

**Working title (claim-staking):** *Allowed, Encouraged, and Left to Decide: What US Universities Ask of Instructors About Generative AI*

**Alternative:** *Delegated but Not Supported: A Bird's-Eye View of Generative AI Policy for Instructors at 303 US Universities*

---

## Abstract (5 sentences, gap-closing)

1. Problem: Generative AI reached classrooms faster than course practice could adapt, and universities answered with policies that mostly hand the decision to instructors.
2. Gap: We do not know what those policies actually ask of instructors, at which points in a course, or how much of it is required versus left to them.
3. What we did: We collected the AI policies of 342 US universities (774 university-wide, school and computing department documents) and synthesized the 5,525 statements addressed to instructors into 249 policies, each traced to its sources, coded by stance, by when in the course it applies, and by whether it is expected of instructors or left to their choice; we then compared them with 173 policies that CS syllabi at 131 universities set for students.
4. Findings (three, one clause each): most policies set duties that hold whatever the instructor decides about AI (145 of 249); they cluster before and at the start of the course (152 of 249) and thin out as the course unfolds; and where policies allowed or encouraged AI, almost none said what that means when work is graded.
5. So what: Instructors are delegated the AI decision and told how to announce it, but left on their own at assessment; we offer the bird's-eye view as a shared vocabulary for institutions revising their policies.

---

## 1 Introduction (Sarkar opening, Burnett stakes)

- **Hook (concrete, from our data):** across the 303 US universities whose AI policies address instructors, the two most widely stated instructions were about one sentence in the syllabus: tell students whether and how AI is allowed (P09.03, 193 universities) and list the allowed and banned uses (P09.02, 191). [TODO: add a dated anchor, e.g. when the first of these statements appeared, if the collection dates allow.]
- **Why it matters:** instructors carry the decision into the course, and students experience AI policy course by course (P04.13: rules differ across courses, 120 universities). What institutions ask of instructors therefore shapes what students are told, how work is assessed, and how misuse is handled.
- **What exists:** studies of university AI policy count stances (ban, allow, delegate) across institutions [TODO: cite McDonald et al. 2025; Moorhouse et al. 2023; An et al. 2025]; CS education work studies syllabi and instructors' views [TODO: cite Lau & Guo 2023; Prather et al. 2023 ITiCSE WG; Zastudil et al. 2023].
- **Gap:** a stance per institution hides what the policy asks of the person who must act on it, and when in the course. No study lays out institutional AI policy from the instructor's side, stage by stage, with every claim traced to its source.
- **In this paper (with bolded numbers, as in the AI Dev paper):** we synthesize the AI policies of **342** US universities into **249** policies addressed to instructors, drawn from **5,525** statements at **303** universities, and compare them with **173** policies that CS syllabi at **131** universities set for students.
- **Research questions (numbered, labeled):**
  - **RQ1 (What institutions ask):** What do US university AI policies ask of instructors, and at which points in a course?
  - **RQ2 (How firmly):** Which of these asks are expected of instructors, and which are left to their choice?
  - **RQ3 (What reaches students):** What do instructors, in their CS syllabi, then ask of students, and where does that differ from what institutions asked of instructors?
- **Contributions:** (1) a bird's-eye view of institutional AI policy for instructors (stance by when in the course), with every policy traced to its sources; (2) the finding that delegation comes with duties about announcing the decision but little support at assessment; (3) an open dataset and website for institutions revising policy.

---

## 2 Background and related work (short; TOCE readers know the context)

- 2.1 Institutional AI policy: stance counts and their limits.
- 2.2 Instructors and AI in CS courses: syllabi, assessment redesign, detection.
- 2.3 Policy as guidance for practice: why the reader's point of view (the actor) matters; parallel to design guidelines (Amershi et al. 2019) and our AI Dev guidelines.

---

## 3 Method (phases, as in the AI Dev paper)

- **3.1 Corpus.** 342 US universities (sampling frame [TODO]); university-wide, school or college, and computing department documents (774); CS syllabi for six frame courses at each university, collected October 2026; every link checked on November 18, 2026 (Table 1: corpus by level).
- **3.2 From statements to policies.** 24,536 statements coded for actor, topic, force and stage (α 0.82 to 0.89); statements that ask the same actor to do the same thing merged into one policy, whatever their wording; each written as a directive to the reader and traced to its statements.
- **3.3 Stance, stage and tag (Table 2: definitions).**
  - *Stance*: what the policy does about AI use (Prohibit, Only listed uses, Allowed with conditions, Encourage, Require, Instructor decides, Cross-cutting duties).
  - *Stage*: when the actor does what is asked (before the course, at the start, during the course, during assessment, when misuse is suspected, over time).
  - *Tag*: **Expected** (the policy says they should or must) or **Choice** (they may, or not), coded by three independent coders (Fleiss κ 0.97); facts and warnings set aside as context.
- **3.4 Themes.** Policies in each cell grouped into themes by three independent coders (mean adjusted Rand 0.74), consensus by medoid; near-duplicates shown as one lead policy with variants; each theme labeled with its actor and tag ("Instructors should ...", "Instructors may ...").
- **3.5 Verification.** Every policy in the instructor and student views checked against its statements by a verifier and an independent second reviewer (117 findings, 113 accepted; corrections to stance, stage, wording and theme, each with its reason).
- **3.6 Threats to validity (Burnett: concede, then bound).** Public documents only; what policies say is not what instructors do; one syllabus per frame course; LLM-assisted coding bounded by agreement statistics, human review [TODO: human audit sample], and source tracing.

---

## 4 Results

> **Note for coauthors on the bold findings (same convention as the AI Dev paper).** Every bold run-in heading takes one form: *"[When in the course], that instructors [what the policies asked]:"*. "That" introduces what the policies asked, so the verb after it is in the base form ("that instructors tell", "that instructors grade"). Claims are about what the documents said, in the past tense ("policies asked", "universities allowed"), never about what instructors do. Each heading is followed by the evidence: the policy IDs, how many universities state them, and one quote in the institution's own words.

### 4.1 A bird's-eye view (Figure 1)

**Figure 1** is the bird's-eye view: rows are stances, columns are when in the course a policy applies, and each cell lists its themes, each tagged Expected or Choice, with counts. The section walks the reader through it once; Sections 4.2 to 4.7 then take one row at a time.

Opening sentence: *The 249 policies that US universities addressed to instructors came from 5,525 statements at 303 universities; 199 were expected of instructors, 45 left the choice to them, and 5 stated facts.*

**(1) Most of what institutions asked held whatever instructors decided about AI:** 145 of the 249 policies are cross-cutting duties, stated by 296 of the 303 universities, against 99 that take a stance on AI use (the other 5 state facts). The bottom row of Figure 1 is larger than all the others combined.

**(2) Institutions front-loaded their asks, before the course and at its start:** 96 policies apply before the course and 56 at its start (152 of 249), against 43 during the course, 11 during assessment and 8 over time. Read left to right, Figure 1 thins out as the course unfolds.

**(3) Where institutions allowed or encouraged AI, they went quiet at assessment:** Encourage has 16 policies during the course and none during assessment; Allowed with conditions has 6 and one. Instructors are told AI is allowed or welcome while students work, and are left on their own to decide what that means when the work is graded. (The PI's example; the empty cell is the finding.)

**(4) Choices clustered where AI was allowed or delegated; limits came as expectations:** 14 of the 21 Allowed-with-conditions policies and 5 of the 7 Instructor-decides policies are choices, against 3 of the 36 Only-listed-uses policies and none of the prohibitions.

**(5) Prohibition was nearly absent:** two policies, each from one university, prohibit anything of instructors; restriction (36 policies, 167 universities) is the institutions' main limit.

Closing sentence (sets up the rows): *We now take the rows in turn, from the most restrictive to the cross-cutting duties.*

### 4.2 Only listed uses (36 policies, 167 universities; 33 Expected, 3 Choice) — Table 3

Opening: where institutions limited AI, they limited the tools and the hands that touch grades and student data, and the limits spread across every stage except over time (13 before the course, 4 at the start, 7 during, 8 at assessment, 3 for misuse).

**(1) Before the course, that instructors use only approved tools and keep some practice free of AI:** P92.01 (27 universities): *"limited to institutionally approved tools that meet the University's privacy and security requirements"* (Yeshiva University). P33.01 (15): *"Conduct assessments during class time, where students have limited access"* (Seton Hall University). P33.04 (13) moves exams to supervised, in-person formats.

**(2) While students worked, that instructors keep student work and data out of AI tools:** P50.08 (39): *"faculty or staff must not input students' coursework, grades, or other non-directory student information into ..."* (University of Arkansas). P59.10 (19): AI supports teaching and does not replace it.

**(3) At assessment, that a human assign the grade:** P46.09 (18): *"instructors are ultimately responsible for assigning grades based on their human evaluation of student work"* (Oregon State University). The one choice at this stage: instructors may use lockdown browsers or limit devices (P33.05, 11).

**(4) When misuse was suspected, that no case rest on a detector alone:** P69.02 (63): *"a report to the Undergraduate Honor Council cannot be based solely on an artificial intelligence ..."* (Vanderbilt University).

Closing: the only row whose limits reach assessment; but its assessment limits concern who grades, not what students may use.

### 4.3 Allowed with conditions (21 policies, 86 universities; 7 Expected, 14 Choice) — Table 4

Opening: the most choice-heavy row; it mostly concerns instructors' own use of AI.

**(1) Before the course, that instructors be free to use AI to prepare their teaching:** P59.01 (50, Choice): *"Faculty may use AI in course design, instructional materials, accessibility supports, simulations, case studies ..."* (Yeshiva University).

**(2) While students worked, that instructors be free to use AI for feedback, with detectors kept in their place:** P59.05 (16, Choice), drafting feedback or a first rubric score; P69.05 (17, Expected): *"Results from AI detection tools should be treated only as potential indicators of misconduct ..."* (University of Maryland, Baltimore).

**(3) Where students' AI use was allowed, the allowance was the instructor's to give:** P14.01 (7) and P91.01 (6), both Choice.

Closing (link to 4.1 finding 3): a single policy reaches assessment, asking instructors to check that AI grading tools give defensible grades (P101.09, 3 universities).

### 4.4 Encourage (30 policies, 165 universities; 23 Expected, 7 Choice) — Table 5

Opening: the row that makes the bird's-eye view's central gap visible: 16 policies during the course, none during assessment.

**(1) Before the course, that instructors try AI themselves and design it into assignments:** P79.01 (64, Choice): *"design opportunities for students to develop AI literacy by incorporating generative AI into your teaching"* (Vanderbilt University); P63.04 (37) and P134.01 (35), Expected.

**(2) During the course, that instructors teach how AI works and model its use:** P44.04 (45): *"Incorporate AI-focused assignments that teach students how to be ethical and responsible users and consumers ..."* (University of Nebraska Omaha); P31.08 (28), students critique AI output; P112.03 (17): instructors are *"expected to model the same standards of transparency and responsible use they require of their ..."* students (University of New Hampshire).

**(3) At assessment, nothing:** no Encourage policy applies when work is graded. Institutions invited AI into the course and said nothing about how invited use counts in a grade.

Closing (open question, as in the AI Dev paper): whether instructors fill this gap themselves is a question for Section 4.8 and the discussion.

### 4.5 Instructor decides (7 policies, 157 universities; 2 Expected, 5 Choice) — Table 6

Opening: few policies, wide reach: 157 universities state at least one.

**(1) Before the course, that instructors make the AI decision and write it down, with templates offered:** P04.02 (82, Expected): *"Decisions about individual course-level policies should remain the sole responsibility of course instructors"* (George Mason University). P110.02 (72, Choice): *"template guideline statements that may help you draft your own course guidelines"* (Utah State University). P04.03 (23, Choice): different rules per assignment.

**(2) When misuse was suspected, that the consequence be the instructor's to decide:** P37.08 (16, Choice): *"faculty can decide to downgrade or fail the student if unpermitted AI use is suspected"* (Wayne State University).

Closing: delegation came paired with a duty to announce the decision (4.6), not with guidance on what to decide.

### 4.6 Cross-cutting duties (145 policies, 296 universities; 131 Expected, 14 Choice) — Table 7

Opening: the bulk of the policy set; duties that hold whatever stance the instructor takes (60 before the course, 42 at the start, 12 during, 1 at assessment, 23 for misuse, 7 over time).

**(1) Before the course, that instructors ground their AI rules in their course and redesign work so AI cannot do it for students:** P83.01 (71): *"make course-level decisions that are appropriate for their specific content and student learning objectives"* (University of Alabama at Birmingham); P35.04 (39): *"Design assignments that require students to demonstrate their own learning, reasoning, analysis, and application"* (Iowa State University); P51.01 (28), fair access and a non-AI alternative.

**(2) At the start, that instructors tell students the rules, plainly and in writing:** the two most widely stated policies of all 249: list allowed and banned uses in the syllabus (P09.02, 191 universities) and tell students whether and how AI is allowed (P09.03, 193): *"Instructors are to provide guidance to students, ideally within the syllabus and/or within specific assignment ..."* (University of Massachusetts Amherst). Also: how to cite AI (P24.03, 83), discuss the rules and their reasons (P66.03, 65), disclose their own AI use (P47.01, 62).

**(3) When misuse was suspected, that instructors talk with the student first and report with evidence:** P57.01 (66): *"approach this conversation as a potential learning moment for students, one that begins with curiosity"* (Colorado School of Mines); P81.03 (57), report to the integrity office; P39.05 (21): *"treat any results generated via AI detection tools ... with extreme distrust"* (Purdue University). The one choice: instructors may use detection tools (P40.07, 47).

**(4) During the course and at assessment, little:** 12 duties during the course, led by stating rules per assignment (P09.09, 85) and checking AI output instructors use (P31.05, 44), and one at assessment (P29.01, 6 universities: assess the student's own voice and work).

Closing: the duties tell instructors how to announce and enforce a decision, more than how to make it.

### 4.7 The near-empty rows: Prohibit and Require (5 policies) — Table 8 (or fold into text)

**(1) Institutions almost never prohibited anything of instructors:** P01.02 (Bucknell University: *"all W courses will emphasize and assign writing to be completed without genAI use"*) and P74.05 (Louisiana State University).

**(2) Requiring disclosure was offered to instructors as a choice, not set as a rule:** P24.01 (32, Choice) and P26.03 (43, Choice): *"Some educators are instructing students to submit a transcript of the conversation with generative AI"* (Duke University).

Context (one sentence, not a row): five facts and warnings at 52 universities, led by the view that bans rarely work (P82.08, 25).

### 4.8 What instructors then asked of students in their CS syllabi (RQ3) — Table 9

Opening: 173 policies for students in CS syllabi at 131 universities, 1,549 statements; 134 Expected, 38 Choice; 160 of 173 apply during the course, none before it, 9 at assessment.

**(1) Where institutions rarely prohibited, syllabi prohibited often:** Prohibit 44 policies at 111 of 131 universities, led by not having AI write assignment code (CT17.c03, 50): *"It is cheating to use AI tools or services, like ChatGPT or Copilot, to generate partial or complete solutions"* (North Carolina State University, CSC 116).

**(2) What institutions offered instructors as a choice, syllabi made a requirement:** Require 41 policies at 82 universities; disclose all AI use (CT25.c01, 40), hand in prompts and chat logs (CT27.c01, 14): *"a TA-accessible link to the conversation history or a list of the prompts used must be included with the hand-in"* (Brown University, CSCI 0410).

**(3) Encouragement nearly vanished:** 2 Encourage policies at 17 universities, against 30 at 165 in institutional documents; *"you are encouraged to use AI tools to design, implement, document, and evaluate your programming assignments"* (Vanderbilt University, CS 4260).

**(4) Assessment stayed thin, and mostly as bans on exams:** 9 of 173 at assessment, led by no AI on exams and quizzes (CT34.c01, 30).

**(5) Syllabi asked almost nothing of instructors themselves:** 13 policies at 19 universities, such as *"I will indicate clearly where and when AI has been used (if at all)"* (University of Vermont, CS 2510).

Caution in text: the two layers have different denominators (303 vs 131 universities); compare shares and directions, not raw counts.

---

## 5 Discussion (bold subsection titles, as in the AI Dev paper)

- **5.1 Delegated, then left at assessment.** The decision is the instructor's (4.5), the duties are about announcing it (4.6), and the encouraged use stops at grading (4.4). Instructors get a mandate and a script, not a model of how AI use counts in a grade. [Connect to assessment literature; what institutions could add: worked examples of AI-aware rubrics, stage by stage.]
- **5.2 Permission at the top, prohibition at the bottom.** Institutions encouraged; CS syllabi prohibited and required disclosure (4.8). Delegation did not produce permissive courses; it produced rules. [Possible explanations to state carefully, as hypotheses: CS assessment of code, autograders, introductory course goals.]
- **5.3 The bird's-eye view as a shared vocabulary.** As with the AI Dev guidelines: institutions, departments and instructors can use the same rows and columns to see what their policy covers and where its empty cells are. Three layers: (1) **institutions** revising policy, (2) **departments** writing CS-specific guidance, (3) **instructors** writing a syllabus statement.
- **5.4 Implications for CS education research.** What to study next: how instructors fill the empty cells; whether students experience the course-by-course variation the policies predict.

## 6 Limitations
(Concede, then bound, as in 3.6; can be merged there per TOCE style.)

## 7 Conclusion
Three sentences of findings, one invitation (use the bird's-eye view to find the empty cells in your own policy), data availability (website, repository, Zenodo [TODO]).

---

## Tables and figures

| No. | What | Source |
|---|---|---|
| Table 1 | Corpus: universities, documents and statements by level | meta.json |
| Table 2 | Definitions: stances, stages, tags (with one example each) | DEFINITIONS.md |
| Figure 1 | Bird's-eye view for instructors (stance by when in the course, themes with Expected/Choice) | the PDF's matrix, redrawn for print |
| Tables 3 to 8 | One per row: its cells by stage, each theme with tag, policy count, lead policy and universities | roles.json, one row each |
| Table 9 | Syllabi vs institutions: stance by stage, counts and shares | roles.json, student course vs instructor institutional |

## Open decisions for the PI

1. Row order in Results: restrictive to cross-cutting (as above), or largest first (cross-cutting first)?
2. RQ3 (syllabi) in this paper, or saved for the student paper?
3. Fold Prohibit and Require into one short subsection (4.7), or give each its own table?
4. Human audit sample before submission (NEXT_STEPS item 1).
