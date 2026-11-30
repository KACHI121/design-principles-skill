# Behavioral evaluation
Run each case in evals.json in a fresh agent session, once with this skill and once with the previous revision or without the skill. Provide identical prompts, tools, and project fixtures. Implementation case 2 requires a disposable existing frontend project; record the project and revision.

Score every expectation as pass, fail, or not evaluated, with evidence from the output and execution trace. Record model, host, revision, date, available tools, and any limitations. Save outputs outside the installed skill directory. Compare user outcomes and task scope, not matching wording.

Also test discovery: a UI critique should select this skill; a database backup task should not. These cases are evaluation inputs, not proof that model behavior has passed. CI validates packaging only.
