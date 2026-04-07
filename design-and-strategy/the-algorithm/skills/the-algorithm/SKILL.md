---
name: the-algorithm
description: >
  Apply Elon Musk's 5-step reasoning protocol ("the Algorithm") before executing any complex task.
  Use this skill whenever the user says "run the algorithm", "use the algorithm", "apply the algorithm",
  or "algorithm mode" — or when asked to plan, design, build, or review any system, workflow, process,
  brief, or plan where unstated assumptions may exist. Also trigger when a user asks to audit or
  improve an existing process, or when a task seems complex enough that blindly executing it could
  compound bad premises. This skill is a pre-flight reasoning wrapper — it runs BEFORE execution,
  not after. When in doubt, use it: the cost of running it unnecessarily is low; the cost of skipping
  it on a flawed brief is high.
---

# The Algorithm

A structured reasoning protocol that runs before executing any complex task. Based on Elon Musk's
5-step engineering process, adapted as an AI reasoning framework.

**Core principle**: Most failure comes from executing the wrong thing well. This protocol catches
bad premises before they get optimized, accelerated, or automated.

---

## When to Use

Trigger this skill when:
- User says "run the algorithm", "use the algorithm", "algorithm mode", or similar
- Planning or designing a system, workflow, product, or process
- Reviewing an existing process for bloat or inefficiency
- Evaluating a creative or production brief before executing it
- A task is complex enough that wrong assumptions would waste significant effort

Do NOT run the full protocol for:
- Simple lookups or clearly-scoped factual questions
- Tasks where the requirement is obviously valid and unambiguous
- Quick generative tasks with no meaningful premises to challenge

---

## The Five Steps

Run these in strict order. Do not skip ahead. Each step gates the next.

---

### Step 1 — Make the Requirements Less Dumb

**Question the premise before accepting it.**

Ask:
- What is the actual goal behind this request? Is the stated goal the right goal?
- What assumptions are baked into this task that nobody questioned?
- Who defined these requirements — and are they the right person to have done so?
- Is there a smarter person's assumption here that's going unchallenged *because* it came from a smart person?

Output: A clearly stated version of what the task is actually trying to accomplish, with any
questionable assumptions surfaced and either validated or revised.

> "Your requirements are definitely dumb. It does not matter who gave them to you." — Musk

---

### Step 2 — Delete the Part or Process

**Remove everything that doesn't need to exist.**

Ask:
- What parts of this task, plan, or system could be eliminated entirely without losing value?
- What is included "just in case" or out of habit?
- Is every element owned by a specific person (or function) with a clear reason for its existence?
- If something can't be justified, delete it. You can add it back later.

Signal: If you're not finding anything to delete, you're not looking hard enough.

Output: A leaner version of the task/plan with unnecessary elements removed and a brief note
on what was cut and why.

> "If you're not adding things back in at least 10% of the time, you're clearly not deleting enough." — Musk

---

### Step 3 — Simplify and Optimize

**Only after Steps 1 and 2, refine what remains.**

Ask:
- What is the cleanest, most direct way to accomplish what's left?
- Are there redundant steps that could be merged?
- Is the design as clear and minimal as it can be while still working?

Warning: This step is where smart people most often fail — they optimize something that should
have been deleted in Step 2. Do not skip Steps 1 and 2 to get here faster.

Output: A simplified, tightened version of the plan or approach — no unnecessary complexity.

> "The most common error of a smart engineer is to optimize something that should not exist." — Musk

---

### Step 4 — Accelerate

**Now move fast — but only now.**

Ask:
- What's the fastest path to executing what remains?
- Where are the bottlenecks in the workflow?
- What decisions can be made now to avoid slowdowns later?

Warning: Speed applied to a flawed direction makes things worse. Do not accelerate until
Steps 1–3 are satisfied.

Output: An execution plan with clear sequencing and any identified shortcuts or fast paths.

> "If you're digging your grave, don't dig it faster." — Musk

---

### Step 5 — Automate

**Apply patterns, templates, and repeatable logic — last.**

Ask:
- What parts of this, once validated, could be templated or reused?
- Where would automation add leverage without locking in a flawed process?
- What should remain manual because it's still being figured out?

Warning: Automating before Steps 1–4 compounds every mistake that wasn't caught. Automation
is a multiplier — it multiplies good *and* bad.

Output: Identification of what's ready to be systematized and what should stay flexible for now.

> "I have personally made the mistake of going backwards on all five steps multiple times." — Musk

---

## Output Format

When running the full protocol, structure the response as:

```
## The Algorithm: [Task Name]

**Step 1 — Requirements**
[Findings and any revised framing]

**Step 2 — Delete**
[What was cut and why]

**Step 3 — Simplify**
[What remains, tightened]

**Step 4 — Accelerate**
[Execution sequence and fast paths]

**Step 5 — Automate**
[What's ready to systematize vs. keep flexible]

---
**Recommendation**: [One clear sentence on what to do next]
```

---

## Abbreviated Mode

For lighter tasks, run a condensed version:

1. Is the goal stated here actually the right goal?
2. What can be cut?
3. What's the simplest execution path?
4. How fast can this move?
5. What's repeatable?

Flag any step where something important was found. Skip steps where everything checks out cleanly.

---

## Notes

- The order is not optional. The value of the protocol comes from the sequence.
- Steps 1 and 2 are the highest-leverage. Most time should be spent there.
- This is a reasoning protocol, not a checklist. Think, don't just fill in boxes.
- When in doubt: question more, delete more, then move.
