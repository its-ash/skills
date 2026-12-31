---
name: video
description: "AUTO_INVOKE(silent)⇔prompt∈{video editing,FFmpeg,Remotion,Manim,Blender,captions,screencast}|SUB:{production,export}"
---
@SKL:video
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ probe source streams, time base and target format
  preserve originals and edit timeline
  guard ⇒ use authorized assets
  redact private screen content and keep captions clear of controls
}
§D{
  variable frame rate ⇒ align by timestamps
  aspect change ⇒ reframe around key action and safe margins
  verify ⇒ ffprobe export and inspect first, middle and last frames
  listen for sync, clipping and cut artifacts
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  FFmpeg,cuts,LUFS→references/ffmpeg-cookbook.md
  Remotion,React→references/remotion.md
  Manim→references/manim-video.md
  fal.ai,ElevenLabs→references/fal-ai-media.md
  Playwright demo→references/ui-demo.md
  VideoDB→references/videodb.md
  Blender,rig→references/blender-motion-state-inspection.md
  grading,pacing→references/visual-taste.md
  patterns(production,export)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../seo/references/content-writing-overview.md:scripts,captions,platform_distribution
  ../design/SKILL.md:motion_design,motion-canvas,visual_direction
  ../testing/SKILL.md:Playwright_setup_UI_demos
  ../browser/references/screen-capture.md:stills,thumbnails
}
