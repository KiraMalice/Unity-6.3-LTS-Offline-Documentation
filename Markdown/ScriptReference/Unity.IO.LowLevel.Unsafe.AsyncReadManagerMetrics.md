---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.html"
source_sha256: 7cfc1cac1baf6df44618928391758a95a4fa0607480c059a3946f235b300739b
---

# AsyncReadManagerMetrics

class in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Manages the recording and retrieval of metrics from the [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md).

The metrics manager records the states and timings of individual read operations, as well as additional, contextual information for certain asset types. The manager collects metrics for C# [AsyncReadManager.Read](Unity.IO.LowLevel.Unsafe.AsyncReadManager.Read.md) operations and read operations from internal Unity systems.  
  
 Begin recording metrics by calling [StartCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StartCollectingMetrics.md) and end recording with [StopCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StopCollectingMetrics.md). You can enable metrics collection when your program first launches using the command-line argument "-enable-file-read-metrics". Turn off metrics when your data collection is finished to avoid the small performance impact associated with metric collection.  
  
 Retrieve metric data by calling [GetMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.md), which returns an array of metrics records. You can also get a summary of the current data with [GetCurrentSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetCurrentSummaryMetrics.md). In both cases, you can choose whether or not to clear the existing metrics when you make these functions calls. If you do not clear the metrics data, then the same records are included in the returned array or summary the next time you get the metrics or a summary. If you do clear the metrics, only new data is included the next time you call either method.  
  
 Call [GetSummaryOfMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetSummaryOfMetrics.md) to summarize the records in an array of [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md) objects (which you have retrieved earlier using [GetMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.md)). When calling either [GetSummaryOfMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetSummaryOfMetrics.md) or [GetCurrentSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetCurrentSummaryMetrics.md), you can filter the data used to compute the summary by passing in a set of [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md) objects.  
  
 The AsyncReadManagerMetrics class is only available in development builds and the Editor. You should guard usage of this class using the scripting define symbol `ENABLE_PROFILER` (as demonstrated in following example).

```csharp
using UnityEngine;
using Unity.IO.LowLevel.Unsafe;

class AsyncReadManagerMetricsSample : MonoBehaviour
{
    const int maxNumberFrames = 10;
    public void Start()
    {
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
        AsyncReadManagerMetrics.StartCollectingMetrics();
#endif
    }

    public void Update()
    {
        if (Time.frameCount > maxNumberFrames)
        {
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
            AsyncReadManagerRequestMetric[] metrics = AsyncReadManagerMetrics.GetMetrics(AsyncReadManagerMetrics.Flags.ClearOnRead);
            AsyncReadManagerMetrics.StopCollectingMetrics();
            Debug.LogFormat("Number of metrics collected: {0}", metrics.Length); // If no reads have been triggered, this will be zero
#endif
        }
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [ClearCompletedMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.ClearCompletedMetrics.md) | Clears the metrics for all completed requests, including failed and canceled requests. |
| [GetCurrentSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetCurrentSummaryMetrics.md) | Gets a summary of the metrics collected for AsyncReadManager read operations since you started data collection or last cleared the metrics data. |
| [GetMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.md) | Returns the current AsyncReadManager metrics. |
| [GetSummaryOfMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetSummaryOfMetrics.md) | Summarizes an array containing AsyncReadManagerRequestMetric records. |
| [GetTotalSizeOfNonASRMReadsBytes](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetTotalSizeOfNonASRMReadsBytes.md) | Returns the amount of data (in bytes) read through systems other than the AsyncReadManager. |
| [IsEnabled](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.IsEnabled.md) | Reports whether the metrics system for the AsyncReadManager is currently recording data. |
| [StartCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StartCollectingMetrics.md) | Begin recording metrics data for AsyncReadManager read operations. |
| [StopCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StopCollectingMetrics.md) | Stop recording metrics data for AsyncReadManager read operations. |
