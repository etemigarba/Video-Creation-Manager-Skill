# Quality Checklist (Release Gate)

Run this at Phase 7 on every deliverable, and use the defaults at Phase 1 for anything the brief leaves open. Each numeric threshold names its source. Standards change, so before high-stakes delivery (broadcast, paid media), reopen the cited source and confirm the current version.

Mark each item **Pass**, **Fail** (with the measured value) or **N/A** (with a reason).

## 1. Story and script
- [ ] The opening seconds state the subject or the promise; the first frame is never blank or a loading state.
- [ ] One message per scene; every scene earns its time against the brief's objective.
- [ ] The script, the on-screen text and the voice-over agree word for word where they overlap.
- [ ] The call to action, if any, is on screen long enough to read (see caption reading rate in §5) and is the final substantive frame.
- [ ] Names, figures, product claims and dates match the user's source material; nothing is invented.

## 2. Composition, safe areas and typography
- [ ] Essential action stays inside the action-safe area and all text and logos inside the graphics-safe area. For 16:9, ITU-R BT.1848-1 sets margins of 3.5 % (action safe) and 5 % (graphics safe) on each edge. Source: ITU-R BT.1848-1 (2015), Table 1.
- [ ] Vertical (9:16) deliverables keep text clear of the platform's interface overlays (caption bar, buttons). Check the target platform's current safe-zone guide at delivery.
- [ ] Text contrast is at least 4.5:1 against its background (3:1 for large text). Source: WCAG 2.2 SC 1.4.3 Contrast (Minimum).
- [ ] Body text on screen at 1080p is large enough to read on a phone; no text shorter than its reading time.
- [ ] Fonts come from the brand pack, or are licensed for video use.

## 3. Brand
- [ ] Colours, logo usage, clear space and type follow the brand pack produced by `/brand-intake`.
- [ ] The logo is the approved version and is not distorted, recoloured or animated in ways the guide forbids.

## 4. Motion and photosensitivity
- [ ] Nothing flashes more than three times in any one-second period, or the flashing stays below the general and red flash thresholds. Source: WCAG 2.2 SC 2.3.1 Three Flashes or Below Threshold (Level A).
- [ ] Easing and timing are consistent across scenes; transitions serve the story and are not decoration.
- [ ] No unintended jitter, frame drops or jumps at scene joins (check by scrubbing the render).

## 5. Captions and accessibility
- [ ] Captions are provided for all prerecorded speech and meaningful sound. Source: WCAG 2.2 SC 1.2.2 Captions (Prerecorded), Level A.
- [ ] Captions match the audio; omitting dialogue or important sound effects is a documented failure (WCAG technique F8).
- [ ] Reading rate is about 160–180 words per minute at most. Source: BBC Subtitle Guidelines.
- [ ] At most two lines per caption, and no more than 42 characters per line. Source: BBC Subtitle Guidelines (two lines); Netflix Timed Text Style Guide (42 characters).
- [ ] Captions sit inside the graphics-safe area and do not cover key on-screen text.
- [ ] A sidecar caption file (SRT or WebVTT) is delivered alongside burned-in captions where the platform accepts it.

## 6. Audio
Measure integrated loudness and true peak with `ffmpeg -i <file> -af ebur128=peak=true -f null -`.

| Destination | Integrated loudness | Max true peak | Source |
|---|---|---|---|
| Broadcast, Europe | −23 LUFS ±0.5 LU | −1 dBTP | EBU R 128 |
| Short-form ads and promos, Europe | −23 LUFS; max short-term −18 LUFS | −1 dBTP | EBU R 128 s1 |
| Broadcast, North America | −24 LKFS ±2 dB | −2 dBTP | ATSC A/85 |
| Online / streaming video (default) | about −16 LUFS for music-led pieces; about −18 LUFS for speech-led pieces | −1 dBTP | AES TD1008 (streaming recommendation) |

- [ ] Loudness and true peak meet the destination row above. Default to the online row when the brief names no broadcaster.
- [ ] YouTube publishes no loudness target; it turns loud uploads down. Do not push masters louder than the online row to "win" loudness.
- [ ] Voice-over is intelligible over music (duck music under speech).
- [ ] No clipping, clicks, or silence gaps at scene joins; music ends on a phrase, not a cut.
- [ ] Music, sound effects and voices are licensed; synthetic voices are used only with the user's consent and the provider's terms.

## 7. Technical delivery
- [ ] Frame rate matches the source and stays constant; common rates are 24, 25, 30, 48, 50 and 60 fps. Source: YouTube recommended upload encoding settings.
- [ ] Master: MP4, H.264 High Profile, progressive scan, closed GOP of half the frame rate, 4:2:0 chroma. Source: YouTube recommended upload encoding settings.
- [ ] SDR video bitrate for upload masters: 1080p about 8 Mbps at 24–30 fps or 12 Mbps at 48–60 fps; 4K 35–45 Mbps or 53–68 Mbps. Source: YouTube recommended upload encoding settings.
- [ ] Audio: AAC-LC, 48 kHz, stereo 384 kbps for upload masters. Source: YouTube recommended upload encoding settings.
- [ ] Each requested aspect ratio exists as a separate file (16:9, 9:16, 1:1, 4:5), re-framed rather than letterboxed unless the user asked for letterboxing.
- [ ] Duration matches the brief and the target platform's current limit (check the platform's own help page at delivery; limits change often).
- [ ] Resolution, frame rate, duration and codec are confirmed with `ffprobe`, not assumed.

## 8. Licensing and compliance
- [ ] Remotion: individuals and organisations of up to three people may use it free; organisations of four or more need a Company Licence. Source: Remotion licence and pricing pages. Run `/remotion-license` when unsure.
- [ ] Every third-party asset (stock, fonts, music, icons, footage) has a recorded licence.
- [ ] Ads follow the destination's advertising rules (claims, disclosures, regulated products); flag anything the user must approve.
- [ ] No real person's likeness or voice is generated without documented consent.

## 9. Files and handover
- [ ] File names follow `<project>_<type>_<aspect>_<duration>s_v<NN>.<ext>`.
- [ ] The project folder holds the brand pack, brief, script, scene plan, source composition, renders, caption files and this checklist with results.
- [ ] The quality report lists every item above with its result and measured value.

## Defaults when the brief is silent
| Item | Default |
|---|---|
| Master resolution | 1920×1080 (16:9) |
| Frame rate | 30 fps (25 fps for European broadcast) |
| Extra formats | 9:16 for social briefs; none otherwise |
| Loudness | Online row in §6 |
| Captions | Burned in for social; sidecar SRT for all |
| Duration | Producer skill's own default (for example, 30–45 s for `launch-video`) |

## Sources
- ITU-R BT.1848-1, Safe areas of wide-screen 16:9 aspect ratio digital productions (2015).
- W3C, WCAG 2.2: SC 1.2.2, 1.4.3 and 2.3.1, and the Understanding documents for each.
- BBC Subtitle Guidelines; Netflix Timed Text Style Guide.
- EBU R 128 (2023) and Supplement s1 (2020); ATSC A/85; AES TD1008 (2021).
- Google, YouTube recommended upload encoding settings (support.google.com/youtube/answer/1722171).
- Remotion licence FAQ and pricing (remotion.dev/docs/license).
