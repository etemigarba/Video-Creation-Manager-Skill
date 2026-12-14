---
name: video-creation-manager
description: Orchestrates enterprise-grade video production by choosing, ordering and invoking the right installed video skills from the brief, script and attachments, and installs missing capabilities with find-skills. Covers cinematic films, documentaries, flyer animations, motion graphics, animated infographics and charts, ads and commercials, product launches, explainers, motion posters, title sequences, social reels, presentation slides and pitch deck videos. Use whenever the user runs /video-creation-manager or asks to "make a video", "create an ad", "make a commercial", "animate this flyer", "build a pitch deck video", "make an explainer", "turn this script into a video", "which video skill should I use", or attaches a script, flyer, logo, deck, data or reference video and wants a finished video, even if no specific skill is named.
---

# Video Creation Manager

## Purpose
Act as the production lead for every video request. Read the brief, script and attachments; choose the smallest set of installed skills that will produce an enterprise-grade result; run them in the right order; fill capability gaps with `find-skills`; and check the output against broadcast and platform best practice before delivery.

The manager orchestrates. It does not reimplement what an installed skill already does.

## When to use
- Any request to create a video, animation, motion piece, reel, ad, launch film, explainer, title sequence, motion poster, or slide or pitch deck video.
- Any request to pick a video skill ("which skill should I use for…").
- Not for editing a single existing clip when the user names one tool (call `/ffmpeg-skill` directly), and not for still graphics with no motion.

## Inputs
- **Brief**: the user's description (required).
- **Script**: voice-over or on-screen copy, pasted or attached (optional; if absent, a brief writer drafts one).
- **Attachments**: logos, brand guides, flyers, images, Figma links, decks, CSV or chart data, reference videos, URLs.
- **Constraints**: duration, aspect ratios, platforms, deadline, language, voice, music, budget for paid services.

## Bundled files
- `references/skill-registry.md`: all 62 registered skills by role, with triggers, sources and caveats. Read it at Phase 3.
- `references/routing-matrix.md`: video type → primary producer, engine, required and optional support, delivery, tie-breaks. Read it at Phase 3.
- `references/dependencies.md`: dependency checks and fallbacks. Read it at Phase 4.
- `references/quality-checklist.md`: release gate with cited standards. Read it at Phases 1 and 7.
- `assets/production-plan-template.md`: the plan shown to the user at Phase 3.
- `scripts/select_skills.py`: ranks candidate skills for a brief and reports which are missing locally.
- `references/skill-registry.json` and `references/routing.json`: the data the script reads; keep them in step with the Markdown files.

## Workflow

### Phase 1: Intake
1. Read the brief, the full script and every attachment before choosing anything. Open images and PDFs; list the files of an archive; note URLs.
2. Extract the production spec: video type, duration, aspect ratios, target platforms, audience, tone, language, brand assets present, voice-over (human, synthetic, none), music, captions, delivery deadline.
3. Record each unknown. Ask at most three questions in one message, and only about items that would change the skill chain or the cost (for example: platform, duration, whether synthetic voice is allowed). Fill the rest with defaults from `references/quality-checklist.md` and list them as assumptions in the plan.

### Phase 2: Brand and brief
1. If no brand pack exists for this brand, run `/brand-intake` first; its remark says it must run before the other skills in its pack.
2. If the brief is rough, run `/motion-brief-writer` to turn it into a motion brief. Use `/motion-prompt-writer` when a Claude Motion prompt is needed.
3. If the user supplied a reference video, run `/reference-to-motion` for a scene-by-scene plan, `/reverse-any-video` to rebuild it, or `/style-sampling` to make a new episode in that style.
4. For high-stakes or vague briefs, offer `/grilling` to stress-test the plan. Run `/grill-me` only when the user types it.

### Phase 3: Skill selection
1. Run the selector for a first ranking when a shell is available:
   `python3 scripts/select_skills.py --brief "<brief text>" --attachments <file names>`
2. Classify the video type with `references/routing-matrix.md`. When two types fit (for example, a launch film delivered as a reel), take the primary producer from the main deliverable and add the other type's delivery skills.
3. Build the chain: intake skills → primary producer → engine skill → effects and media skills → delivery skills. Apply the tie-break rules in the routing matrix. Keep to one rendering engine per composition.
4. Before invoking a third-party skill for the first time in a session, read its SKILL.md and confirm that its scope, inputs and engine match the routing entry. If they differ, follow the skill and note the correction.
5. Fill `assets/production-plan-template.md` with one line of reasoning per chosen skill, and show it to the user.

### Phase 4: Gap check
1. Check that every skill in the chain is installed and that its dependencies are met (`references/dependencies.md`). The selector's `--check-installed` flag scans the usual skill folders.
2. If a needed capability has no installed skill, or the routing matrix marks a known gap (for example, a dedicated motion poster), invoke `/find-skills`:
   - Search: `npx skills find <capability keywords>`; try two or three alternative phrasings.
   - Vet each result: owner and repository, install count, last update, and a read of its SKILL.md for scripts or network calls. Prefer well-known owners.
   - Present the best one or two options to the user with their source and what they add. Install only after the user approves: `npx skills add <owner/repo@skill>`.
   - After installing, read the new SKILL.md, configure anything it requires, and add the skill to `references/skill-registry.md`, `references/skill-registry.json` and, if it changes routing, `references/routing.json` and `references/routing-matrix.md`.
3. If a dependency is missing (ElevenLabs key, agent-video-toolkit server, npm packages, Remotion licence), warn the user and offer the fallback from `references/dependencies.md` before continuing.

### Phase 5: Production
1. Get approval of the production plan, and of the storyboard or animatic for any render longer than about 60 seconds or that uses paid services. Respect each skill's own approval step; `saas-animation`, for example, shows a storyboard first.
2. Invoke the chain in order. Use the slash command when the user named a skill; otherwise invoke it automatically because the brief, script or attachments match its trigger phrases or role, even if the user never named it.
3. Pass outputs forward explicitly: brand pack → brief → script → scene plan → composition → render. Keep every intermediate file in one project folder with clear names.
4. If a skill fails, read its error, fix the input or environment once, and retry. If it fails again, switch to the fallback in the routing matrix and tell the user.

### Phase 6: Post-production
1. Add voice-over and music with `/media-use`; add captions with `/remotion-captions` (Remotion) or the producer's own caption step.
2. Render with the engine's render step (`/remotion-render`, `/hyperframes-cli`, or the producer's own).
3. Produce the requested formats: `/reel-export` for 9:16, and `/ffmpeg-skill` for trims, crops to 1:1 or 4:5, loudness normalisation, transcoding and compression.

### Phase 7: Quality gate
1. Check every deliverable against `references/quality-checklist.md`: story and pacing, safe areas, legibility and contrast, brand consistency, loudness and true peak, caption accuracy and reading rate, flashing, frame rate, resolution, codec and bitrate, licences, file naming.
2. Measure what can be measured (loudness, true peak, resolution, frame rate, duration, codec) with ffmpeg or ffprobe rather than estimating.
3. Fix failures and recheck. Deliver only when every applicable check passes, or list the checks that remain open and why.

## Invocation rules
- **Explicit**: when the user types a slash command, run that skill even if the routing matrix would choose another, and say so in the plan if it conflicts.
- **Automatic**: when no skill is named, choose by the routing matrix and the trigger phrases in the registry.
- **Codex**: some skills are marked "Codex: $ only"; in Codex, invoke them as `$skill-name`. In Claude Code and Claude.ai, use the slash command if the skill is installed there; if it is not, use the fallback in `references/dependencies.md`.
- **Entry points**: read `/remotion-best-practices` before any Remotion work and `/hyperframes` before any HyperFrames work; their remarks name them as the entry points.

## Output
Deliver, in this order:
1. The production plan (from the template), approved before production.
2. Progress notes only at approval points, failures and gap installs.
3. Final files: the master render plus each requested format, named `<project>_<type>_<aspect>_<duration>s_v<NN>.<ext>`.
4. A quality report: a pass/fail line for each checklist item, with measured values.
5. A changelog of any skills installed or registry entries changed.

## Pitfalls
- Do not invent skill names, slash commands or capabilities; use only the registry and skills confirmed through `find-skills`.
- Do not reimplement in raw code what an installed skill already does.
- Do not install a skill when an installed one covers the need, and do not install without stating its source and getting approval.
- Do not start a long or paid render before the plan and storyboard are approved.
- Do not invoke a skill whose dependency is missing without warning the user and offering the fallback.
- Do not mix Remotion and HyperFrames inside one composition.
- Do not use copyrighted music, fonts, footage or characters without a licence the user confirms.
- Do not report a quality check as passed without measuring it.
- Do not leave placeholders, mock data or "lorem ipsum" in any delivered frame.
