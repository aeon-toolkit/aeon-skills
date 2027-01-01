---
name: aeon
description: Use when writing, reviewing or migrating Python time series code with aeon. Covers estimator selection, array shapes, dataset loaders, classification, regression, clustering, forecasting, anomaly detection, segmentation and similarity search.
license: BSD-3-Clause
metadata:
  author: aeon-toolkit
  version: "1.0.0"
  aeon_version: "1.7.0"
---

# Working with aeon

Check the active interpreter and `aeon.__version__` first. The examples below
use aeon 1.7.0. For another version, verify imports and signatures against the
installed package and its matching [API reference](https://www.aeon-toolkit.org/en/stable/api_reference.html).

## Identify the prediction unit

- One label or continuous outcome per recording means classification or
  extrinsic regression. Use a collection shaped
  `(n_cases, n_channels, n_timepoints)` and a target per case.
- A collection without labels can be clustered. Keep a singleton channel axis
  for univariate cases. For unequal lengths, use a list of channel-by-time
  arrays with the same channels in the same order.
- For one series, check whether the goal is future values, anomaly scores or
  change points. Pass `(n_timepoints,)` for one channel. For multiple channels
  check the time axis before passing a two-dimensional array.

## Choose a starting point

| Goal | Import |
| --- | --- |
| Classification | `from aeon.classification.convolution_based import RocketClassifier` |
| Extrinsic regression | `from aeon.regression.distance_based import KNeighborsTimeSeriesRegressor` |
| Clustering | `from aeon.clustering import TimeSeriesKMeans` |
| Forecasting | `from aeon.forecasting.stats import Theta` |
| Anomaly scores | `from aeon.anomaly_detection.series.distance_based import KMeansAD` |
| Change points | `from aeon.segmentation import ClaSPSegmenter` |
| Subsequence matches | `from aeon.similarity_search.subsequence import MASS` |

Filter by the properties of the actual data. Check the chosen class's
`get_class_tags()` for `python_dependencies` before instantiating it.

```python
import aeon
from aeon.utils.discovery import all_estimators

tags = {"capability:multivariate": True, "capability:unequal_length": True}
models = all_estimators(type_filter="classifier", tag_filter=tags)
print(aeon.__version__, [name for name, cls in models])
```

## Run a small check

Use bundled data for a reproducible example. For named archives, import
`load_classification`, `load_regression`, `load_forecasting` or
`load_anomaly_detection` from `aeon.datasets`. Check whether a download is
needed. Inspect the return type before unpacking.

```python
from aeon.classification.convolution_based import RocketClassifier
from aeon.datasets import load_gunpoint

X, y = load_gunpoint(split="train")
X_test, y_test = load_gunpoint(split="test")
print(RocketClassifier(random_state=42).fit(X, y).score(X_test, y_test))
```

Keep future values out of training. For a non-seasonal Theta baseline,
`forecast(y)` predicts one step. Check for multi-step support per forecaster.

```python
from aeon.datasets import load_airline
from aeon.forecasting.stats import Theta

y = load_airline()
forecast = Theta().iterative_forecast(y[:-12], prediction_horizon=12)
print(abs(forecast - y[-12:]).mean())
```

## Review the result

- Use `aeon.transformations.collection` for collections. For point errors,
  use `sklearn.metrics`. When migrating from sktime, translate the horizon
  explicitly and check parameter names with `inspect.signature`.
- Fit transformations on training cases only. Preserve existing splits and
  prevent overlapping windows or repeated subjects leaking across folds.
- For MASS, fit on a collection and query with `(n_channels, length)`. Report
  the case index, window start and distance.
- Run each example independently. Report the version, shapes, split, metric
  and any untested optional dependency. Distinguish a smoke test from a
  comparison of model performance.
