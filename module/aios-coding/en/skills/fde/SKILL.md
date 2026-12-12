---
name: fde
description: Runs a coding assignment through six phases from its goal to a verified handover. Use only on explicit invocation with a one or two sentence goal.
disable-model-invocation: true
---

# AIOS Coding

Start only on explicit invocation. [Codex invocation policy](agents/openai.yaml). Load only the linked guide for the current phase. Use the single project plan and notes. When resuming, also read the last handover and recheck the current state.

1. Clarify [requirements](phases/01.md). Check startup, record the goal, constraints and open decisions.
2. Write the [plan](phases/02.md). Each requirement has an ID and a verifiable acceptance criterion. Start only one independent step.
3. Agree on the [contract](phases/03.md). The step is ready and its required contract complete.
4. Test and [implement](phases/04.md). Supply the evidence required by the step type. Check the index before an authorized commit. For further steps return to phase 2.
5. [Verify](phases/05.md) with `bug-scan` and `precommit-review`. Both reports cover the complete current state. Repeat affected phases after changes.
6. Write the [handover](phases/06.md). State results, remaining decisions and limits. Report completion only when acceptance criteria and the handover check pass.
