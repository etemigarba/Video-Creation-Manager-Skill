# Production Plan: {project name}

**Prepared:** {date} · **Status:** Awaiting approval

## 1. Brief as understood
| Item | Value | Source (brief / script / attachment / default) |
|---|---|---|
| Video type | {type from the routing matrix} | |
| Objective | {what the viewer should think or do} | |
| Audience | {who} | |
| Duration | {seconds} | |
| Formats | {16:9 master; 9:16; 1:1; 4:5} | |
| Platforms | {YouTube, LinkedIn, broadcast, event screen…} | |
| Tone and style | {adjectives; reference if any} | |
| Voice-over | {human / synthetic (provider) / none} | |
| Music | {licensed track / library / none} | |
| Captions | {burned in / sidecar / both} | |
| Language(s) | {languages} | |
| Brand pack | {exists / to create with /brand-intake} | |

## 2. Inputs received
- {file name}: {what it is and how it will be used}

## 3. Skill chain
| Step | Skill | Invocation | Why this skill | Output passed on |
|---|---|---|---|---|
| 1 | `/brand-intake` | automatic | {reason} | brand pack |
| 2 | `/{brief writer}` | automatic | {reason} | motion brief |
| 3 | `/{primary producer}` | {slash / automatic} | {reason} | {scene plan / composition} |
| 4 | `/{engine entry point}` | automatic | {reason} | project setup |
| 5 | `/{effects or media skill}` | automatic | {reason} | {assets} |
| 6 | `/{render skill}` | automatic | {reason} | master render |
| 7 | `/{delivery skill}` | automatic | {reason} | format exports |

**Engine:** {Remotion / HyperFrames / producer's own} · **Reason:** {tie-break applied}

## 4. Gap check
| Capability needed | Installed skill | Result |
|---|---|---|
| {capability} | {skill or "none"} | {covered / install proposed: owner/repo@skill (source, installs, last update) / fallback used} |

## 5. Dependencies
| Dependency | Status | Action |
|---|---|---|
| {ElevenLabs / npm install / server / Remotion licence / ffmpeg} | {OK / missing} | {fallback or request} |

## 6. Approval points
- [ ] This plan
- [ ] Storyboard or animatic (before any render longer than about 60 s or any paid service)
- [ ] Final cut before format exports

## 7. Quality targets
{Loudness row, caption rules, frame rate, resolution, codec from references/quality-checklist.md}

## 8. Assumptions
- {each default applied and why}

## 9. Deliverables
- `{project}_{type}_{aspect}_{duration}s_v01.mp4` for each format
- Caption files (SRT/WebVTT)
- Quality report
