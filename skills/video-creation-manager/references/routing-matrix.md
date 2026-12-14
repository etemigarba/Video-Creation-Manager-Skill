# Routing Matrix

Routes are derived from each skill's trigger phrases and remarks in the user's installed-skills table. Before first use of a route, read the chosen skills' SKILL.md files and correct this file if a skill's actual scope differs.

| Video type | Primary producer | Engine | Required support | Optional support | Delivery |
|---|---|---|---|---|---|
| Cinematic film / movie | `cinematic-film` | Engine used by cinematic-film (confirm in its SKILL.md) | `brand-intake`, `motion-brief-writer`, `media-use`, `remotion-captions` | `title-sequence-3d`, `reference-to-motion`, `video-shotcraft`, `style-sampling` | `remotion-render`, `ffmpeg-skill`, `reel-export` |
| Documentary | `cinematic-film` | Engine used by cinematic-film (confirm in its SKILL.md) | `motion-brief-writer`, `media-use`, `remotion-captions` | `video-transcribe`, `yt-dlp`, `video-keyframes`, `video-notes`, `remotion-maps`, `animated-chart` | `remotion-render`, `ffmpeg-skill` |
| Flyer animation | `flyer-animator` | Engine used by flyer-animator (confirm in its SKILL.md) | — | `brand-intake`, `media-use`, `loop-cover` | `reel-export`, `ffmpeg-skill` |
| General animation / brand reveal | `remotion-motion-designer` | Remotion (remotion-best-practices) | `brand-intake`, `remotion-best-practices` | `motion-effects`, `remotion-markup`, `gsap-core`, `media-use` | `remotion-render`, `ffmpeg-skill` |
| Motion graphics (lower thirds, overlays, kinetic type) | `remotion-motion-graphics` | Remotion (remotion-best-practices) | `remotion-best-practices`, `remotion-elements` | `motion-kit`, `motion-effects`, `remotion-markup`, `hyperframes-registry` | `remotion-render`, `ffmpeg-skill` |
| Animated infographic / data chart | `animated-chart` | Engine used by animated-chart (confirm in its SKILL.md) | `motion-brief-writer` | `motion-effects`, `remotion-maps`, `media-use`, `remotion-captions` | `remotion-render`, `reel-export`, `ffmpeg-skill` |
| Ad / commercial | `remotion-motion-designer` | Remotion (remotion-best-practices) | `brand-intake`, `motion-brief-writer`, `media-use`, `remotion-captions` | `motionmaxxing`, `video-shotcraft`, `newsletter-promo`, `motion`, `motion-effects` | `remotion-render`, `ffmpeg-skill`, `reel-export` |
| Product launch | `launch-video` | Engine used by launch-video (confirm in its SKILL.md) | `brand-intake`, `media-use` | `apple-launch-film`, `saas-animation`, `video-shotcraft`, `title-sequence-3d`, `remotion-captions` | `remotion-render`, `reel-export`, `ffmpeg-skill` |
| Explainer | `vox-explainer` | Engine used by vox-explainer (confirm in its SKILL.md) | `motion-brief-writer`, `media-use`, `remotion-captions` | `video_toolkit`, `animated-chart`, `remotion-maps` | `remotion-render`, `ffmpeg-skill` |
| Motion poster | `loop-cover` | Engine used by loop-cover (confirm in its SKILL.md) | `brand-intake` | `motion-effects`, `flyer-animator`, `find-skills` | `ffmpeg-skill`, `reel-export` |
| Title sequence | `title-sequence-3d` | Engine used by title-sequence-3d (confirm in its SKILL.md) | `brand-intake` | `media-use`, `motion-effects` | `remotion-render`, `ffmpeg-skill` |
| Social reel / short | `motion-video-director` | Engine used by motion-video-director (confirm in its SKILL.md) | `remotion-captions`, `reel-export` | `milestone-reveal`, `newsletter-promo`, `loop-cover`, `media-use` | `reel-export`, `ffmpeg-skill` |
| Presentation slides (video) | `slideshow` | HyperFrames (hyperframes) | `hyperframes` | `animated-chart`, `media-use`, `figma`, `hyperframes-registry` | `hyperframes-cli`, `ffmpeg-skill` |
| Pitch deck video | `slideshow` | HyperFrames (hyperframes) | `hyperframes`, `brand-intake`, `media-use` | `grilling`, `animated-chart`, `motion-brief-writer`, `figma` | `hyperframes-cli`, `ffmpeg-skill` |

## Known gaps

- **Motion poster:** No installed skill is dedicated to motion posters. loop-cover covers looping covers; if the brief needs parallax, layered depth or a cinemagraph, run the gap check with find-skills.

## Special cases

| When | Use | Rule | Detection keywords |
|---|---|---|---|
| User supplies a reference video and wants the same look or structure | `reference-to-motion`, `reverse-any-video`, `style-sampling` | reference-to-motion for a scene-by-scene plan; reverse-any-video to rebuild the video itself; style-sampling to make a new episode in an existing style. | like this video, reference video, recreate, same style, in this style, copy this |
| Milestone celebration (followers, users, revenue) | `milestone-reveal` | — | milestone, followers, subscribers, celebrate |
| Newsletter promotion | `newsletter-promo` | — | newsletter |
| Comparing AI models on one brief | `model-showdown` | — | compare models, ai models, model comparison, showdown |
| Code-drawn kinetic typography film | `motion-kit` | — | kinetic typography, kinetic type, code-drawn |
| Cinematic product video captured from a live web app | `video-shotcraft`, `agent-browser` | — | web app, webapp, from my app, screen capture, product tour |
| Brand sting generated from a website URL | `motionmaxxing` | — | brand sting, from my website, website url |
| Video product or app built on Remotion | `remotion-saas`, `remotion-interactivity` | — | video app, video saas, template editor, remotion app |
| Figma designs supplied | `figma` | — | figma |
| Request is vague or high-stakes and the plan needs stress-testing | `grilling`, `grill-me` | — | stress-test, grill, challenge my plan |

## Tie-break rules

1. flyer-animator vs flyer-animator-v1: use flyer-animator (V2, adds the zoom tour). Use flyer-animator-v1 only when the user asks for V1 or V2 fails on the input.
2. launch-video vs apple-launch-film vs saas-animation vs video-shotcraft: launch-video for a standard 30-45 s product launch; apple-launch-film when the user asks for an Apple-style, minimal premium film; saas-animation for a software app launch that needs a storyboard approved first; video-shotcraft when footage should be captured from a running web app.
3. Ad / commercial: remotion-motion-designer by default; motionmaxxing for a short brand sting built from a website; video-shotcraft for web-app product ads; newsletter-promo for newsletters; motion only when the user can work with its Chinese-language instructions.
4. Explainer: vox-explainer by default; video_toolkit when the agent-video-toolkit server is available and the user supplies a written brief.
5. Remotion vs HyperFrames: follow the engine the primary producer uses. Otherwise choose HyperFrames when the source is a web page or HTML, or the user names it; choose Remotion for React codebases, data-driven or parameterised renders, and Remotion captions. Do not mix engines in one composition; convert with remotion-to-hyperframes only on request.
6. ffmpeg-skill vs ffmpeg: ffmpeg-skill when files must actually be edited (trim, caption, transcode); ffmpeg when the user wants the command explained or written.
7. grilling vs grill-me: grilling is triggered automatically; grill-me runs only when the user types /grill-me.
8. Render step: remotion-render applies only to Remotion compositions and hyperframes-cli only to HyperFrames projects. When the producer skill renders its own output, use its render step and keep ffmpeg-skill and reel-export for finishing.

## Detection keywords

The selector script matches these against the request, script and attachment names. A keyword match alone is a candidate, not a decision; confirm with the brief.

- **Cinematic film / movie:** cinematic, film, movie, short film, narrated film, trailer
- **Documentary:** documentary, docuseries, history of, story of, investigation
- **Flyer animation:** flyer, poster to video, event flyer, animate this flyer, leaflet
- **General animation / brand reveal:** animation, animate, brand reveal, logo reveal, logo animation
- **Motion graphics (lower thirds, overlays, kinetic type):** motion graphics, lower third, overlay, kinetic typography, kinetic type, callout, title element
- **Animated infographic / data chart:** infographic, chart, graph, data, statistics, dashboard video, map route
- **Ad / commercial:** ad, advert, commercial, promo, brand sting, sting, tvc, spot
- **Product launch:** product launch, launch video, launch film, release video, announce, new feature, app launch
- **Explainer:** explainer, explain, how it works, vox, tutorial, walkthrough, educational
- **Motion poster:** motion poster, animated poster, cinemagraph, living poster, animated cover
- **Title sequence:** title sequence, opening titles, 3d title, intro, credits
- **Social reel / short:** reel, short, tiktok, vertical, story, 9:16, instagram
- **Presentation slides (video):** presentation, slides, slideshow, deck, keynote, webinar
- **Pitch deck video:** pitch deck, investor, pitch, fundraising, demo day
