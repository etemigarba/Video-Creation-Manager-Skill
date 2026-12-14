# Skill Registry

Source: the user's table of installed video skills. It has 81 data rows, which reduce to **62 unique skills** once duplicates are merged. Where a skill appears more than once, its trigger phrases are merged and the newest ("Refreshed") entry is authoritative.

The machine-readable copy is `skill-registry.json`, which `scripts/select_skills.py` reads. When you add a skill (after a `find-skills` install, for example), update both files.

## Merged duplicates

`cinematic-film`, `animated-chart`, `apple-launch-film`, `brand-intake`, `launch-video`, `loop-cover`, `milestone-reveal`, `model-showdown`, `motion-brief-writer`, `motion-effects`, `motion-prompt-writer`, `newsletter-promo`, `reel-export`, `reference-to-motion`, `title-sequence-3d`, `vox-explainer`, `remotion-best-practices`, `hyperframes` (18 skills).

## Pre-production and intake (8)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `brand-intake` | `/brand-intake` | Set up my brand / Set up my brand for these video skills | charlie947 | charlie947; run first for that pack |
| `motion-brief-writer` | `/motion-brief-writer` | Write me a motion brief / Turn my rough idea into a motion brief | charlie947 | — |
| `motion-prompt-writer` | `/motion-prompt-writer` | Write me a Motion prompt / Write a Claude Motion prompt | charlie947 | — |
| `reference-to-motion` | `/reference-to-motion` | Make something like this video / Turn this reference into a scene-by-scene plan | charlie947 | — |
| `reverse-any-video` | `/reverse-any-video` | Recreate this video | heygen-com | — |
| `style-sampling` | `/style-sampling` | Make an episode in this style | heygen-com | — |
| `grill-me` | `/grill-me` | (manual only) | — | New. Starts grilling |
| `grilling` | `/grilling` | Grill me on this plan | — | New |

## Format-specific producers (21)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `cinematic-film` | `/cinematic-film` | Make a cinematic documentary about… / Make a narrated cinematic film about our product | Moh4696 | — |
| `animated-chart` | `/animated-chart` | Animate my chart / Make an animated chart for LinkedIn | charlie947 | — |
| `apple-launch-film` | `/apple-launch-film` | Make an Apple-style launch video / Make an Apple-style launch film | charlie947 | — |
| `launch-video` | `/launch-video` | Make a product launch video / Make a 30-45s product launch video | charlie947 | — |
| `loop-cover` | `/loop-cover` | Make my cover a looping GIF / Turn this cover into a looping video | charlie947 | — |
| `milestone-reveal` | `/milestone-reveal` | Celebrate 10k followers / Celebrate 10k users with a short clip | charlie947 | — |
| `model-showdown` | `/model-showdown` | Compare three AI models in a video / Compare three AI models on one motion brief | charlie947 | — |
| `newsletter-promo` | `/newsletter-promo` | Make a promo for my newsletter / Make a promo video for this newsletter | charlie947 | — |
| `title-sequence-3d` | `/title-sequence-3d` | Make a 3D title intro / Make a cinematic 3D title sequence | charlie947 | — |
| `vox-explainer` | `/vox-explainer` | Make a Vox-style explainer | charlie947 | Codex: $ invocation only (per table); charlie947; Codex: $ only |
| `motion-video-director` | `/motion-video-director` | Direct and edit a reel for me | mattypark | ElevenLabs (voice); mattypark; may need ElevenLabs |
| `remotion-motion-graphics` | `/remotion-motion-graphics` | Make a lower third in Remotion | fernandokaraka | Node.js + Remotion; Remotion licence check |
| `remotion-motion-designer` | `/remotion-motion-designer` | Animate a brand reveal | myceldigital | Node.js + Remotion; Remotion licence check |
| `slideshow` | `/slideshow` | Build a presentation deck | heygen-com | — |
| `motionmaxxing` | `/motionmaxxing` | Make a brand sting from my website | Tejashmakwana | ElevenLabs (voice); Tejashmakwana; may need ElevenLabs |
| `flyer-animator` | `/flyer-animator` | Animate this flyer | — | From the V2 file; adds the zoom tour |
| `flyer-animator-v1` | `/flyer-animator-v1` | Animate this flyer with V1 | — | From the V1 file; renamed |
| `saas-animation` | `/saas-animation` | Make a product launch animation for my app | — | From the v2 file; shows a storyboard for approval first |
| `video_toolkit` | `/video_toolkit` | Make an explainer from this brief | — | agent-video-toolkit server; Needs the agent-video-toolkit server |
| `motion-kit` | `/motion-kit` | Make a code-drawn kinetic typography film | — | New. This is Every Frame is Code |
| `video-shotcraft` | `/video-shotcraft` | Make a cinematic product video from my web app | — | npm install per project; New. Each video project needs npm install |

## Rendering engines and frameworks (5)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `motion` | `/motion` | Make a product promo animation | risingjerry | Instructions written in Chinese; risingjerry; instructions in Chinese |
| `remotion-best-practices` | `/remotion-best-practices` | Help with my Remotion code / Help me with this Remotion project | remotion-dev | Node.js + Remotion; Remotion licence check; remotion-dev; already installed, refreshed; Entry point for the Remotion skills |
| `remotion-create` | `/remotion-create` | Create a new Remotion video | remotion-dev | Node.js + Remotion; Remotion licence check |
| `hyperframes` | `/hyperframes` | Make a video with HyperFrames / Make a video from this page with HyperFrames | heygen-com | Node.js + HyperFrames; heygen-com; start here; Read this one first for HyperFrames |
| `gsap-core` | `/gsap-core` | Animate these cards with GSAP | — | GSAP library; 8 official GSAP skills |

## Effects, elements and assets (7)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `motion-effects` | `/motion-effects` | Build a chart morph effect / Apply a premium motion effect | charlie947 | — |
| `remotion-elements` | `/remotion-elements` | Add a title element | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-maps` | `/remotion-maps` | Animate a route on a map | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-markup` | `/remotion-markup` | Improve this animation's effects | remotion-dev | Node.js + Remotion; Remotion licence check |
| `hyperframes-registry` | `/hyperframes-registry` | Add a glitch transition | heygen-com | Node.js + HyperFrames |
| `figma` | `/figma` | Use this Figma design in my video | heygen-com | — |
| `frontend-design` | `/frontend-design` | Design a distinctive landing page | — | — |

## Audio, captions and media (7)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `remotion-captions` | `/remotion-captions` | Add animated captions | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-multimedia` | `/remotion-multimedia` | Process media with Mediabunny | remotion-dev | Node.js + Remotion; Remotion licence check |
| `media-use` | `/media-use` | Add music and a voiceover | heygen-com | — |
| `video-keyframes` | `/video-keyframes` | Pull frames from this video | Paldom | Codex: $ invocation only; Paldom; Codex: $ only |
| `video-notes` | `/video-notes` | Turn this video into notes | Paldom | Codex: $ invocation only; Paldom; Codex: $ only |
| `video-transcribe` | `/video-transcribe` | Transcribe this YouTube video | Paldom | Codex: $ invocation only; Paldom; Codex: $ only |
| `yt-dlp` | `/yt-dlp` | Download the audio from this link | helix4u | Codex: $ invocation only; helix4u; Codex: $ only |

## Post-production and delivery (6)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `reel-export` | `/reel-export` | Make this a vertical reel / Turn this video into a vertical reel | charlie947 | — |
| `remotion-render` | `/remotion-render` | Render the video | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-studio` | `/remotion-studio` | Preview my video | remotion-dev | Node.js + Remotion; Remotion licence check |
| `hyperframes-cli` | `/hyperframes-cli` | Render my HyperFrames project | heygen-com | Node.js + HyperFrames |
| `ffmpeg-skill` | `/ffmpeg-skill` | Trim and caption this MP4 | npm | ffmpeg binary; edits files in place; npm; edits files |
| `ffmpeg` | `/ffmpeg` | Give me an ffmpeg command to… | n0an | ffmpeg binary; n0an; header repaired |

## Utilities (8)

| Skill | Slash command | Trigger phrases | Source | Dependencies / caveats |
|---|---|---|---|---|
| `remotion-docs` | `/remotion-docs` | Search the Remotion docs | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-interactivity` | `/remotion-interactivity` | Make layers editable in Studio | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-license` | `/remotion-license` | Do I need a Remotion license? | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-saas` | `/remotion-saas` | Build a video app with Remotion | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-upgrade` | `/remotion-upgrade` | Upgrade Remotion | remotion-dev | Node.js + Remotion; Remotion licence check |
| `remotion-to-hyperframes` | `/remotion-to-hyperframes` | Convert this to HyperFrames | heygen-com | Node.js + Remotion; Remotion licence check; Node.js + HyperFrames |
| `agent-browser` | `/agent-browser` | Open this site and click through the signup | — | agent-browser CLI; Refreshed. Its CLI is present |
| `find-skills` | `/find-skills` | Is there a skill for PDF forms? | — | — |
