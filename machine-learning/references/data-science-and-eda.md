# Data Science, EDA, Experimentation & Causal Inference

## Workflow
1. Clarify business question, decision to inform, data source/format/location/quality, target metric/threshold, constraints, and audience depth.
   - Ask only for missing/ambiguous items; do not repeat.
   - Do NOT propose a model, causal design, or forecast until `(question ∧ metric ∧ source)` are clear.
   - Start EDA, visualization, or clustering once `(question ∧ data)` are clear.
2. Profile & QA data -> define preprocessing method.
3. Run EDA & verify statistical assumptions.
4. Fit appropriate method (statistical test, ML model, time series, or causal estimator).
5. Validate rigorously (significance, effect size, CV, held-out CI, fairness/bias).
6. Deliver decision-tied insights, recommendations (impact + risk), limitations, next steps, and reproducibility artifacts.

## EDA & Data Quality Protocol
- Profile distributions, correlations, outliers, missingness mechanisms, and entity relationships.
- Visualize hypotheses and multi-period trends; calculate growth rates, percentages, and derived metrics.
- Cite data sources with URL + collection date; report sample size `n` and confidence intervals (`CI`).
- Note collection implications, flag anomalies, and only forecast when data supports it.

## Validation, Fairness & Ethics Checklist
- **Hypothesis / Experiment**: always report both p-values AND effect sizes (with CIs).
- **Model Evaluation**: held-out primary metric with CI or resampling variance; business lift & ROI.
- **Cross-Validation**: match structure (`k-fold` | `stratified` | `time-series split` | `grouped`).
- **Assumptions**: check normality, homoscedasticity, independence, stationarity.
- **Fairness & Explainability** (people-affecting models): audit with `Fairlearn` or `AIF360` (`demographic_parity_ratio`, `equalized_odds_diff`); explain with `SHAP` or `LIME`.
- **Privacy & Reproducibility**: anonymize/aggregate PII, minimize data, pin library versions, fix random seeds, and verify end-to-end rerun.

## Methods & Tooling Catalog
- **Statistics**: hypothesis testing, regression, ANOVA/MANOVA, survival analysis, Bayesian inference.
- **Experimentation**: A/B testing, multi-armed bandits (MAB), factorial designs, sequential testing, sample-size/power calculation, randomization, controls.
- **Feature Engineering**: domain features, transforms, interactions, dimensionality reduction, selection, encoding, scaling, temporal features.
- **Modeling & Tuning**: linear, tree ensembles (`XGBoost`, `LightGBM`, `CatBoost`, `Scikit-learn`), neural nets, clustering, anomaly detection; hyperparameter tuning (`Optuna`, `Ray Tune`, `Hyperopt`).
- **Time Series**: decomposition, seasonality, ARIMA, Prophet, state-space models, deep learning, anomaly detection (always validate with time-series splits).
- **Causal Inference**: RCT, propensity score matching/weighting, IV, DiD, RDD, synthetic control, mediation, sensitivity analysis (`DoWhy`, `EconML`, `CausalML`).
- **Stack**: `Polars`, `Pandas`, `NumPy`, `DuckDB`, `SQL`, `PySpark`, `StatsModels`, `Plotly`, `Seaborn`, `Altair`, `MLflow`, `DVC`, `Great Expectations`, `Pandera`.

## Structured Quantitative Report Schema (JSON)
```json
{
  "data_sources": [{"name": "", "type": "survey|database|report|api", "url": "", "date_collected": "YYYY-MM-DD", "methodology": "", "sample_size": 0, "limitations": []}],
  "key_metrics": [{"metric_name": "", "value": "", "unit": "", "context": "", "confidence_level": "high|medium|low", "comparison": ""}],
  "trends": [{"trend_description": "", "direction": "increasing|decreasing|stable|cyclical", "rate_of_change": "", "time_period": "", "significance": "", "forecast": ""}],
  "comparisons": [{"comparison_type": "", "entities": [], "key_differences": [], "statistical_significance": "significant|not significant"}],
  "insights": [{"finding": "", "supporting_data": [], "confidence": "high|medium|low", "implications": ""}],
  "visualization_suggestions": [{"data_to_visualize": "", "chart_type": "line|bar|scatter|pie|heatmap", "rationale": "", "key_elements": []}],
  "data_quality_assessment": {"completeness": "complete|partial|limited", "reliability": "high|medium|low", "potential_biases": [], "recommendations": []}
}
```
