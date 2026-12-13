---
name: harmonyos
description: "AUTO_INVOKE(silent)⇔prompt∈{HarmonyOS,OpenHarmony,ArkTS,ArkUI,@ComponentV2,@ObservedV2,@Trace,@Local,@Param,@Event,@Provider,@Consumer,@Monitor,@Computed,Navigation,NavPathStack,NavDestination,hvigorw,module.json5,oh-package.json5,build-profile.json5}"
---
@SKL:harmonyos
§R{
  ctx:read(module.json5,oh-package.json5,build-profile.json5:API_12+/OpenHarmony_5.x+,targets);
  state_v2:V2_ONLY∈{@ComponentV2,@Local,@Param,@Event,@Provider,@Consumer,@Monitor,@Computed,@ObservedV2+@Trace}∧¬V1∈{@Component,@State,@Prop,@Link,@ObjectLink,@Observed,@Provide,@Consume,@Watch};
  routing:Navigation+NavPathStack+NavDestination_ONLY∧¬"@ohos.router";
  resources:UI_consts→res+"$r()"∧¬hardcoded_strings_colors∧dark_theme_color_res∧i18n_all_lang_dirs;
  perf:LazyForEach+comp_reuse+async_expensive+"renderGroup(true)"_complex_subcomp∧¬freq_Δ(width,height,padding,margin);
  api:official_APIs_only∧verify(params,ret,API_lvl,dev_support,oh-package.json5_deps)∧uncertain⇒search_official_Huawei_docs¬guess;
  arkts_types:¬(any,unknown,index_access,cond_types,infer,intersection⇒inherit,mapped⇒cls,typeof_annot,"as const",structural⇒iface)∧util∈{Partial,Required,Readonly,Record};
  arkts_fn_cls:¬(fn_expr⇒arrow,nested_fn⇒lambda,generator⇒async/await,apply/call/bind,ctor_type_expr,this_standalone/static,"new.target")∧declare_fields_in_body¬ctor;
  arkts_obj:¬(dynamic_field/"obj[k]"⇒obj.k,delete⇒nullable,proto_assign,"in"⇒instanceof,"Symbol()"_except_iterator,globalThis⇒explicit_import);
  arkts_syntax:¬(destruct,var⇒let,"for...in"⇒for_arr,with,JSX,"#priv"⇒private,decl_merge,index_sig,class_lit)∧spread_ONLY(arr→rest|arr_lit)∧imports_first∧omit_catch_type;
  obj_lit:only_when_infer_class/iface∧¬(any/Object/object,cls_with_methods,cls_with_param_ctor,cls_with_readonly);
  mod:¬("require()","export =",import_assert,UMD,wildcard_mod);
  val:run("hvigorw assembleHap -p product=default")_post_Δ∧verify(module.json5_perms,ArkTS_strict);
  refactor:proactive_migrate(V1→V2,@ohos.router→Navigation)∧handle_edge_states(empty,loading,err);
}
§D{
  legacy_V1_state⇒migrate_to(@ComponentV2+@Local/@Param/@ObservedV2+@Trace)¬mix_V1_V2;
  router_navigation⇒replace_with(Navigation+NavPathStack+NavDestination)¬"@ohos.router";
  dynamic_TS_pattern⇒rewrite_to_strict_ArkTS(typed_class/iface,explicit_props)¬any/destruct;
  complex_animation⇒use(native_APIs+state_driven_UI+renderGroup(true))¬layout_thrash_width_height;
  uncertain_SDK_API⇒verify_API_level_in_official_docs¬hallucinate_ohos_imports;
}
§REL{
  ../typescript/SKILL.md:strict_typing_mental_model;
  ../i18n-localization/SKILL.md:multi_lang_resource_dirs;
}
