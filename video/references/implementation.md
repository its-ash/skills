@REF:implementation
@PARENT:[video](../SKILL.md)
§SCOPE{optional patterns for production and export; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  goal:edit_real_footage(compress,structure,augment)¬gen_whole_video;
  pipeline(ordered,1_job/layer,skip=∅):capture(Screen_Studio,Playwright,camera)→plan(transcript→EDL)→cut(FFmpeg)→compose(Remotion|Manim)→generate(ElevenLabs/fal.ai)→polish(Descript/CapCut);
  structure>style:transcript→topics→dead_sections(pauses,tangents,retakes)→EDL(timestamps);
  ref_driven:set_look_first(visual-taste.md)→edit;
  ∀deterministic_op(split,trim,concat,proxy,audio_extract,loudness,transcode,whisper_ASR)⇒FFmpeg(7.1_LTS|8.0+|9.x;`-fps_mode`¬`-vsync`);
  FFmpeg(`-c copy`)⇒keyframe_cuts_only;frame_exact_cuts∨web_MP4⇒re-encode(`-pix_fmt yuv420p -movflags +faststart`);
  repeated(overlay∨scene)⇒Remotion_4x(`@remotion/media`+`mediabunny`¬`@remotion/media-parser`;`useDelayRender()`¬raw`delayRender()`);
  gen_only(asset∉existing)∧require(user_approval_first;cost∧uploads_data)∧run(`search`/`find`/`estimate_cost`_pre_gen);
  human_polish_layer←{pacing,caption_cleanup,color,final_mix,export};
  pre/post(live_editor∨DAW Δ):save(versioned_checkpoint)∧verify(file_exists);API_readback⇒mem_state≠disk_save;
  handoff:track_separate_states(rendered_media,editable_project,creative_approval);
  MIDI_audio:match_pitches(target_instrument_note_map)∧audition(clip_may_be_silent);
  reconstructed_proj:native_load∧save∧sort_events(time)∧verify(sample_links,mutes)∧audition_export(silence_check);
  editor_bridge:capability_handshake_before_new_cmds∧¬enable(upload∨training_telemetry)_side_effect;
  Blender_5+:`action.fcurves`/`groups`/`id_root`_REMOVED⇒use_slotted_actions(`action_slot`+`channelbag.fcurves`)
}
§D{
  long_rec→short_clips⇒transcript+scene/silence_detect→EDL→FFmpeg_batch_cut¬manual_scrub;
  local_ASR_subtitles⇒FFmpeg8+`whisper`_filter∨Remotion_whisper_cpp¬paid_API_when_offline;
  web_delivery_encode⇒H.264(`yuv420p`+`faststart`)∨AV1(`libsvtav1`)¬raw_WebM_or_unoptimized_MP4;
  overlays∨lower_thirds∨charts∨templates⇒Remotion¬manual_keyframes_per_video;
  precise_tech∨diagram_anim⇒Manim(v0.22+,`--seed`,`.always`)¬Remotion∨real_footage;
  scripted_web_demo⇒Playwright_v1.59+`page.screencast`∨`recordVideo`(ui-demo.md)¬unscripted_screen_capture;
  polished_adhoc_screen_rec⇒Screen_Studio¬raw_OS_recorder;
  narration⇒ElevenLabs(`eleven_v3`|`eleven_flash_v2_5`;`elevenlabs-mcp`)∨VideoDB:generate_voice¬synthetic_voice_whole_video;
  music∨SFX∨b-roll∨thumbnails⇒fal.ai(Veo3.1|Kling|Seedance|FLUX|Nano_Banana;verify_slug_first)¬gen_shootable_footage;
  server_search∨timeline∨smart_reframe⇒VideoDB(MCP:`https://mcp.videodb.io/mcp`|`videodb.editor`4-layer)¬local_tools_when_upload_disallowed;
  aspect(9:16∨1:1)_from_16:9⇒FFmpeg_center_crop∨VideoDB_smart_reframe(track_subject)¬letterbox;
  Blender_rig∨pose_wrong⇒inspect_state(blender-motion-state-inspection.md)¬trust_render
}
