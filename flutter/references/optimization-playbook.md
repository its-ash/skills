@REF:flutter/optimization-playbook
§RENDER{
  budget:60fps≈16ms|120fps≈8.33ms(target:4ms_UI+4ms_Raster);
  impeller:default@(iOS,Android_API29+);¬disable(`EnableImpeller`/`FLTEnableImpeller`)_unless_tracked_engine_bug;
  build_cost:{
    localize_`setState()`@smallest_leaf;
    extract_`StatelessWidget`_cls(¬`_build*()`_helpers);pass_static_subtree_via_`child`_in_`AnimatedBuilder`/`ValueListenableBuilder`;
    `const`_ctors(re-enable_`prefer_const_*`_in_`analysis_options.yaml`—removed_from_default_`flutter_lints`);
    NEVER_override_`operator ==`_on_`Widget`(O(N²)+kills_devirtualization)
  };
  lists:lazy_builders(`ListView.builder`,`GridView.builder`,`SliverList`);ban_`shrinkWrap: true`_on_dynamic/long_lists→`CustomScrollView`+Slivers;
  raster:¬`Opacity`_in_anim(use_`AnimatedOpacity`/`FadeInImage`);¬unnecessary_`saveLayer()`/`Clip.antiAliasWithSaveLayer`;
  offload:heavy_JSON/crypto/img⇒`Isolate.run()`(Web⇒`compute()`);
}
§MEM_IMG{
  dispose:∀owned∈{`TextEditingController`,`AnimationController`,`ScrollController`,`FocusNode`,`PageController`,`TabController`,`StreamSubscription`,`Timer`}⇒`dispose()`/`cancel()`∈`State.dispose()`;chk_`if(!mounted)return;`_post_`await`;
  leak_ci:`dev_dependencies`+=`leak_tracker_flutter_testing: any`+`LeakTesting.enable()`∈`test/flutter_test_config.dart`;
  img_cache:{
    math:32bit_bitmap=`w*h*4B`(1000²≈3.8MiB,3840x2160≈31.6MiB,4000²≈61MiB_vs_~100MiB_default_`ImageCache`);
    fix:CDN_resize+`cacheWidth`/`cacheHeight`(`memCacheWidth`/`memCacheHeight`_in_`cached_network_image`)*`MediaQuery.devicePixelRatioOf(context)`(or_`useLogicalCacheSize: true`);
    caveats:`Image.network`=mem_only(disk⇒`cached_network_image`);Web_ignores_`cacheWidth`/`cacheHeight`
  };
}
§SIZE_BUILD{
  measure_first:{
    Android:`flutter build appbundle --release --analyze-size --target-platform android-arm64`;
    iOS:`flutter build ipa --release --analyze-size`;
    diff:load_`*-code-size-analysis_*.json`→DevTools_App_Size_Diff
  };
  r8:{
    keep_`isMinifyEnabled=true`+`proguard-android-optimize.txt`(¬`minifyEnabled=false`,¬`android.enableR8.fullMode=false`);
    opt_in:`android.r8.optimizedResourceShrinking=true`(AGP_9+_default);filter_locales_`resourceConfigurations`;ship_`.aab`_¬universal_APK
  };
  assets_deps:PNG/JPG(>200KB)→WebP;tree-shake_icons|simple_SVG;min_font_weights;prune(`dart pub global run dependency_validator`,unused_assets:`flutter_gen`+`dcm check-unused-code`);audit_heavy_plugins(`webview_flutter`,`google_maps_flutter`,unused_Firebase);
}
