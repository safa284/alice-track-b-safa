def top_feature_importances(model, feature_cols: list, n: int = 10) -> list:
    """Returns the n most important features, using the model's built-in
    feature_importances_ (available for tree-based models like Random Forest
    and XGBoost, not for Linear Regression)."""
    if not hasattr(model, "feature_importances_"):
        return []

    pairs = list(zip(feature_cols, model.feature_importances_))
    pairs.sort(key=lambda p: p[1], reverse=True)
    return [{"feature": f, "importance": round(float(v), 4)} for f, v in pairs[:n]]