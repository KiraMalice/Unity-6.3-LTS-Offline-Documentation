---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetSummaryOfMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetSummaryOfMetrics.html"
source_sha256: 296c3fd163fd41fbd4676e34e2ee04e393f46f79a8e2712608de55e257967bb5
---

# [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).GetSummaryOfMetrics

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics GetSummaryOfMetrics(AsyncReadManagerRequestMetric[] metrics);
```

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics GetSummaryOfMetrics(List<AsyncReadManagerRequestMetric> metrics);
```

### Parameters

| Parameter | Description |
| --- | --- |
| metrics | Array of previously collected AsyncReadManagerRequestMetrics. |

### Returns

**AsyncReadManagerSummaryMetrics**
Calculated summary of the given metrics.

### Description

Summarizes an array containing [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md) records.

You can access the metrics collected for [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) read operations by calling [GetMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.md).

---

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics GetSummaryOfMetrics(AsyncReadManagerRequestMetric[] metrics,
Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters metricsFilters);
```

## Declaration

```csharp
public static Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics GetSummaryOfMetrics(List<AsyncReadManagerRequestMetric> metrics,
Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters metricsFilters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| metrics | List of previously collected AsyncReadManagerRequestMetrics. |
| metricsFilters | [Filters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md) to apply to the data used in calculating the summary. |

### Returns

**AsyncReadManagerSummaryMetrics**
Calculated summary of given metrics that match the filters.

### Description

Summarizes [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md) records that match the specified filter.

The summary returned is calculated from any data in the specified `metrics` list that matches the `metricsFilters`.
See AsyncReadManagerMetricsFilters.ctor for information about filter creation.
You can access the metrics collected for [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) read operations by calling [GetMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.md).
