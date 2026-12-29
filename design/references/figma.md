@REF:figma
§REL{../SKILL.md:parent_workflow(load_first);../../frontend/SKILL.md:React/Next;../../typescript/SKILL.md:TS;../../browser/references/screen-capture.md:capture;../ux-research-overview.md:UX}
§WHEN{figma_URL|node_id,gen_framework_code_from_design,figma_MCP_avail,existing_DS}
§CFG:prereqs_setup{
  MCP:Dev_Mode(`https://mcp.figma.com/mcp`|Figma_Desktop_local);
  project:DTCG_tokens(←Figma_vars)+Code_Connect(when_present);
```bash
claude mcp add --transport http figma https://mcp.figma.com/mcp   # Claude Code
codex mcp add figma --url https://mcp.figma.com/mcp                 # Codex CLI
# complete OAuth login then restart client
```
  MCP_fail⇒pause→run_setup→resume
}
§PAT:workflow{
  1_id_node:{URL:`/design/<fileKey>/...?node-id=<nodeId>`(e.g.`https://figma.com/design/kL9xQn2VwM8pYrTb4ZcHjF/DesignSystem?node-id=42-15`⇒`fileKey=kL9xQn2VwM8pYrTb4ZcHjF`,`nodeId=42-15`);figma-desktop⇒open_file⇒`nodeId`_only};
  2_fetch:`get_design_context(fileKey="<fileKey>",nodeId="<nodeId>")`+`get_variable_defs`+`get_libraries`(attached_DS)→map_tokens+Code_Connect;truncated⇒`get_metadata(fileKey="<fileKey>",nodeId="<nodeId>")`→child_ids→`get_design_context(fileKey="<fileKey>",nodeId="<childNodeId>")`;remote_MCP⇒write/canvas_tools_avail;
  3_screenshot:`get_screenshot(fileKey="<fileKey>",nodeId="<nodeId>")`(keep_for_validation);
  4_assets:MCP_assets_endpoint;rules:{`localhost`_URL⇒use_direct,¬external_icon_pkgs,¬placeholder_when_real_src_exists};
  5_translate:MCP_output(React+TW)=blueprint¬final;TW_utils→project_DS_tokens;reuse_existing(btns,inputs,icons,layout);follow_project(routing,state,data-fetch,DS_dir,naming);
  6_parity:use_context_tokens;prefer_project_tokens(minimal_space/size_tweak_for_match);WCAG_2.2_AA(contrast,visible_focus,targets≥24px);¬hard-coded_vals(constants/tokens);
  7_validate_vs_screenshot:{layout(space/align/size),type(family/size/weight/lh),colors,states(hover/active/disabled),responsive(bp/constraints),assets(imgs/SVGs),a11y(contrast/ARIA)}⇒iterate_on_diff
}
§PAT:code_connect_and_drift{
  code_connect(`.figma.tsx`):co-locate`<Component>.figma.tsx`next_to_DS_component_so_Figma_Dev_Mode+MCP_return_real_DS_imports_and_props¬generic_Tailwind;
```tsx
import figma from "@figma/code-connect";
import { Button } from "./Button";
figma.connect(Button, "https://figma.com/design/<fileKey>?node-id=1-2", {
  props: {
    variant: figma.enum("Variant", { Primary: "primary", Ghost: "ghost" }),
    disabled: figma.boolean("Disabled"),
    label: figma.string("Label"),
    icon: figma.instance("Icon"),
  },
  example: ({ variant, disabled, label, icon }) => (
    <Button variant={variant} disabled={disabled} icon={icon}>{label}</Button>
  ),
});
```
  cli:`npx figma connect parse`→`npx figma connect publish`(run_in_CI_on_DS_PR_merge);supports_`figma.children`,nestedProps,variant_restrictions;
  token_drift_CI:export_Figma_Variables(REST_API_`/v1/files/:key/variables/local`∨Variables_Sync_action)→normalize_to_W3C_DTCG(`$value`,`$type`)→diff_vs_repo_`design-tokens.json`+Style_Dictionary_5_build;fail_PR_on(unmapped_token,hex_vs_oklch_drift,missing_dark_mode_alias,breaking_token_rename)
}
§R{
  MCP_out=ref¬final_style;map_tokens_pre_code;reuse/extend_components(new⇔0_match);
  assets=MCP_only(¬ext_icon_libs);TS_types;¬inline_styles(unless_dynamic);
  @container_queries>viewport_bp_for_components;record_new_components/deviations_in_handoff
}
§CHK{MCP_configured+authed,fileKey+nodeId_ok,get_design_context_reviewed,screenshot_saved,assets_downloaded,TW→tokens,DS_components_reused,code_connect_.figma.tsx_synced,Figma_vars_vs_DTCG_drift_CI_green,parity_validated,WCAG_2.2_AA_pass,lint+typecheck_pass,new_components+deviations_noted}
§ERR{
  truncated⇒get_metadata→fetch_children_individually;
  asset_load_fail⇒verify_MCP_endpoint+use_localhost_direct;
  token_mismatch⇒prefer_project_tokens+minimal_space_tweak;
  visual_diff⇒compare_side_by_side+check_tokens+realign_constraints
}
§URLS{https://developers.figma.com/docs/figma-mcp-server/,https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma}
