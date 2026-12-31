@REF:implementation
@PARENT:[testing](../SKILL.md)
§SCOPE{optional patterns for behavior and regression; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  TDD⇒write(failing_test)→run∧observe_valid_RED→write(min_code)→run(full_suite)→refactor(while_green);
  1_observable_behavior_per_test∧present_tense_name(e.g.`creates user with valid data`);
  group⇒nested_`describe`(Rendering,User_interactions)∨`Test<Unit>`class;
  test_data⇒factories(TS)∨factory_fixtures(pytest)w/(defaults+overrides)∧override_only_needed_fields;
  mock_only_external_boundaries(network@MSW,email,analytics,clock)∧keep_core_logic_real;
  Py_mock⇒patch@lookup_site_used_by_CUT∧`autospec=True`∧`AsyncMock`(awaited_deps);
  mock_isolation⇒Vitest5(`clearMocks:true`_default)|Jest30(`clearMocks:true`∨`beforeEach(jest.clearAllMocks)`)|`pytest-mock`(auto_reset);
  assert_on(outputs,UI/ARIA_roles,effects)∧¬(internal_state∨mock_calls_unless_call≡contract);
  ∀(promise∨coroutine)⇒`await`(missing_`await`⇒false_pass);
  Py_async⇒`pytest-asyncio`1.x:`asyncio_default_fixture_loop_scope="function"`∧¬removed_`event_loop`_fixture;
  runner_fit⇒Vitest5(Node≥22.12,Vite/TS/React)|`node:test`(zero_dep_Node22+)|`bun test`(Bun)|Jest30(RN/legacy)|pytest9(`[tool.pytest]`,native_`subtests`);
  component_lane⇒RTL(logic/hooks)⊕Vitest_Browser_Mode(`vitest-browser-react`)/Playwright_CT(layout/real_browser_APIs)⊕Playwright_E2E(multi_page);
  no_fixed_sleeps⇒web-first_locators,`findBy*`,`waitFor`,`waitForResponse`,`page.clock`¬(`waitForTimeout`∨`sleep`∨`networkidle`);
  a11y⇒`axe`(`vitest-axe`|`jest-axe`|`@axe-core/playwright`)∈interactive_UI+manual_kbd/SR_pass;
  ∀Δ⇒run(targeted+full_suite)∧coverage_Δ≥0∧¬claim_PASS_unrun
}
§D{
  many_cases∧same_logic⇒`it.each`⊕`@pytest.mark.parametrize`(kw_only_`indirect`/`ids`/`scope`)⊕pytest9_`subtests`¬copy_pasted_tests;
  async_fn⇒`async`+`await`+`pytest-asyncio`1.x(`loop_scope`)+`AsyncMock`¬fire_and_forget∨custom_`event_loop`;
  element_appears_later⇒`findBy*`⊕`waitFor`⊕Playwright_web-first_locator¬`waitForTimeout`∨`networkidle`;
  element_absent⇒`queryBy*`→`toBeNull()`¬`getBy*`_in_try_catch;
  HTTP_API_mock⇒MSW_v3(`msw/http`,`onUnhandledFrame:'error'`,resolver_`cookies`)¬mocking_`fetch`_internals;
  time_or_timers⇒`vi.useFakeTimers()`⊕`page.clock.install()`¬wall_clock_waits;
  DB_in_unit_test⇒in_memory_SQLite_fixture+`yield`¬shared_dev_DB;
  zero_dep_Node_lib⇒`node:test`+`node:assert`+`mock`¬heavy_runner_setup;
  React_components_hooks_MSW_axe⇒react-testing.md¬snapshot_only_tests;
  real_CSS_layout_or_browser_APIs⇒Vitest_Browser_Mode(`@vitest/browser-playwright`+`vitest-browser-react`)⊕Playwright_CT¬heavy_JSDOM_mocks;
  UI_structure_regression⇒`toMatchAriaSnapshot()`⊕`toHaveScreenshot()`¬brittle_DOM_snapshots;
  full_user_flow_in_browser⇒playwright.md¬unit_tests_w_heavy_DOM_mocks;
  flaky_test⇒find(shared_state,timing,order)∧fix_root_cause(../../debug/SKILL.md)¬retries_to_hide;
  AI_written_code⇒ai-regression-testing.md¬trust_same_model_self_review
}
