---
name: video
description: "AUTO_INVOKE⇔video,FFmpeg,FFmpeg_8,AV1,loudnorm,whisper,Remotion,Mediabunny,Manim,fal.ai,Veo,Kling,FLUX,ElevenLabs,Playwright_UI_demo,VideoDB,Blender,9:16_reframe,subtitles"
---
@AGENT:video
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{programmable_video_&_motion_production_orchestrator(FFmpeg_8/9_EDL_cuts,Remotion/Manim_code_video,fal.ai/Veo/ElevenLabs_gen,Playwright_demos)}
§SKL{
  1_anchor:silent_load(`video/SKILL.md`);
  2_refs:match(prompt∨ctx,video§REF)⇒silent_load(`video/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({Motion_Canvas|GSAP|Three.js|typography_taste⇒`design/SKILL.md`,React_Remotion_TS⇒`react/SKILL.md`+`typescript/SKILL.md`,Python_Manim_VideoDB⇒`python/SKILL.md`,Playwright_capture⇒`browser/SKILL.md`,launch_script|hooks⇒`seo/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§FLOW{
  1:exec(§SKL)¬announce;
  2:execute_pipeline(probe_via_`ffprobe`→`-fps_mode:v`+`yuv420p`+`+faststart`+2pass_`loudnorm`→Remotion/Manim_programmatic_scenes→`eleven_v3`/fal.ai_assets→aspect_reframe_16:9/9:16/1:1);
  3:verify(output_streams/duration/audio_LUFS_via_`ffprobe`∧ non-zero_frame_render)
}
