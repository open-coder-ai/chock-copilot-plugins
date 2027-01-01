---
name: eu-ai-act
description: "EU AI Act duties: high-risk triage, prohibited practices and transparency. Load when building or changing a system that uses AI and may reach people in the EU."
---

# eu-ai-act

These texts advise. Nothing in this plugin blocks, asks or runs. A line such as `on(tool_use): warn(...)` names a
check that chock or the policy's own plugin can run.

Read a text's file when it applies to the work, and only that one.

| Text | Status | About | File |
|---|---|---|---|
| `eu-ai-act-high-risk-triage` | draft | Warns when code puts an AI system into an EU AI Act Annex III high-risk domain — biometrics, critical infrastructure, education, employment, essential services and credit, law enforcement, migration, justice and elections — and asks for an owner of the Article 9-15 obligations before the capability ships. Use when adding scoring, ranking, eligibility, or screening over people. Do NOT use for banned practices (see eu-ai-act-prohibited-practices) or for systems with no natural-person impact. | `references/eu-ai-act-high-risk-triage.md` |
| `eu-ai-act-prohibited-practices` | draft | Advisory rule that tells the agent to decline AI practices banned outright by EU AI Act Article 5: social scoring, untargeted facial-image scraping, emotion inference at work or school, biometric categorisation by sensitive traits, profiling-only predictive policing, subliminal or vulnerability-based manipulation, real-time remote biometric ID in public spaces, and NCII/CSAM generators. Use when a feature request names any of these. Do NOT use for lawful biometric verification, fraud detection, or safety/medical emotion detection. | `references/eu-ai-act-prohibited-practices.md` |
| `eu-ai-act-transparency` | draft | Keep EU AI Act Article 50 duties in the code: disclose to a person that they are interacting with an AI system, mark generated audio, image, video, and text in a machine-readable format, and label deepfakes. Use when adding a chatbot or assistant surface, a generation endpoint, or an export path for model output. Do NOT use for assistive editing that does not substantially alter the input, or for internal batch jobs with no human recipient. | `references/eu-ai-act-transparency.md` |
