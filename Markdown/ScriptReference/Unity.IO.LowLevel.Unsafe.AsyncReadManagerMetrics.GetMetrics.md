---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.html"
source_sha256: 2ef25f39cc810e73a45311093ef86339c92e29d22e93b4435e59ddf7f87ea517
---

# [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).GetMetrics

## Declaration

```csharp
public static AsyncReadManagerRequestMetric[] GetMetrics(Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.Flags flags);
```

## Declaration

```csharp
public static AsyncReadManagerRequestMetric[] GetMetrics(Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters filters,
Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.Flags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Flags to control the behaviour, including clearing the underlying completed metrics after reading. |
| filters | (Optional) The [filters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md) to control the data returned. |

### Returns

**AsyncReadManagerRequestMetric[]**
Array of [read request metrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md) currently stored in the AsyncReadManager, which can be filtered by passing [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).

### Description

Returns the current [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) metrics.

This function can filter the metrics collected by passing [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).
See AsyncReadManagerMetricsFilters.ctor for information about filter creation.

```csharp
using Unity.IO.LowLevel.Unsafe;
using UnityEngine;
public class AsyncReadManagerMetricsSample : MonoBehaviour
{
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
    void Start()
    {
        AsyncReadManagerMetrics.StartCollectingMetrics();
    }

    void Update()
    {
        AsyncReadManagerRequestMetric[] thisFrameMetrics = AsyncReadManagerMetrics.GetMetrics(AsyncReadManagerMetrics.Flags.ClearOnRead);
        foreach (AsyncReadManagerRequestMetric metric in thisFrameMetrics)
        {
            if (metric.State == ProcessingState.Completed)
            {
                double bandwidthMBPerSecond = metric.SizeBytes / (metric.TotalTimeMicroseconds - metric.TimeInQueueMicroseconds);
                Debug.LogFormat($"Asset name:\"{metric.AssetName}\", bandwidth = {bandwidthMBPerSecond}MB/s");
            }
        }
    }

#endif
}
```

---

## Declaration

```csharp
public static void GetMetrics(List<AsyncReadManagerRequestMetric> outMetrics,
Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.Flags flags);
```

## Declaration

```csharp
public static void GetMetrics(List<AsyncReadManagerRequestMetric> outMetrics,
Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters filters,
Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.Flags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outMetrics | The pre-allocated list to store the metrics in. |
| flags | Flags to control the behaviour, including clearing the underlying completed metrics after reading. |
| filters | (Optional) The [filters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md) to control the data returned. |

### Description

Writes the current [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) metrics into the given List.

This function can filter the metrics collected by passing [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).
See AsyncReadManagerMetricsFilters.ctor for information about filter creation.

```csharp
using Unity.IO.LowLevel.Unsafe;
using System.Collections.Generic;
using UnityEngine;
public class AsyncReadManagerMetricsSample : MonoBehaviour
{
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
    void Start()
    {
        AsyncReadManagerMetrics.StartCollectingMetrics();
    }

    void Update()
    {
        List<AsyncReadManagerRequestMetric> thisFrameMetrics = new List<AsyncReadManagerRequestMetric>();
        AsyncReadManagerMetrics.GetMetrics(thisFrameMetrics, AsyncReadManagerMetrics.Flags.ClearOnRead);
        foreach (AsyncReadManagerRequestMetric metric in thisFrameMetrics)
        {
            if (metric.State == ProcessingState.Completed)
            {
                double bandwidthMBPerSecond = metric.SizeBytes / (metric.TotalTimeMicroseconds - metric.TimeInQueueMicroseconds);
                Debug.LogFormat($"Asset name:\"{metric.AssetName}\", bandwidth = {bandwidthMBPerSecond}MB/s");
            }
        }
    }

#endif
}
```
