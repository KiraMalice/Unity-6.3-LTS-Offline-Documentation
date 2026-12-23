---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.html"
source_sha256: 585d437a077b8203e24c3243bd9fcacf90248495b1965ba35ef256f85cfbed37
---

# AsyncReadManagerMetricsFilters

class in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Defines a filter for selecting specific categories of data when summarizing [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) metrics.

Pass a filter to [AsyncReadManagerMetrics.GetCurrentSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetCurrentSummaryMetrics.md) or [AsyncReadManagerMetrics.GetSummaryOfMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetSummaryOfMetrics.md) to limit the summary to the categories of data specified in the filter. For each category supported by the `AsyncReadManagerMetricsFilters`, you can specify either a single value or an array of values.

```csharp
using Unity.IO.LowLevel.Unsafe;
using UnityEngine;

public class GetMetricsSummarySample : MonoBehaviour
{
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
    AsyncReadManagerMetricsFilters m_SummaryFilter;

    public void Start()
    {
        AsyncReadManagerMetrics.StartCollectingMetrics();
        // Create a filter for mesh and texture file reads that have been completed or failed
        AssetLoadingSubsystem[] assetLoadingSubsystems = new AssetLoadingSubsystem[] { AssetLoadingSubsystem.Texture, AssetLoadingSubsystem.Mesh };
        m_SummaryFilter = new AsyncReadManagerMetricsFilters(assetLoadingSubsystems);
        m_SummaryFilter.SetStateFilter(new ProcessingState[] { ProcessingState.Completed, ProcessingState.Failed });
    }

    public void Update()
    {
        if (Time.frameCount == 10)
        {
            AsyncReadManagerSummaryMetrics summary = AsyncReadManagerMetrics.GetCurrentSummaryMetrics(m_SummaryFilter, AsyncReadManagerMetrics.Flags.ClearOnRead);
            Debug.Log($"Average bandwidth for Completed or Failed reads of Textures or Meshes: {summary.AverageBandwidthMBPerSecond} MB/s.");
        }
    }

#endif
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters-ctor.md) | Constructor for an instance of the Summary Metrics Filters, used to filter the metrics data that is included in the calculation of a summary. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.ClearFilters.md) | Clears all the filters on an existing AsyncReadManagerMetricsFilters instance. |
| [RemovePriorityFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.RemovePriorityFilter.md) | Remove the Priority filters from an existing SummaryMetricsFilters instance. |
| [RemoveReadTypeFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.RemoveReadTypeFilter.md) | Remove the ReadType filters from an existing SummaryMetricsFilters instance. |
| [RemoveStateFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.RemoveStateFilter.md) | Remove the State filters from an existing SummaryMetricsFilters instance. |
| [RemoveSubsystemFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.RemoveSubsystemFilter.md) | Remove the Subsystem filters from an existing SummaryMetricsFilters instance. |
| [RemoveTypeIDFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.RemoveTypeIDFilter.md) | Remove the TypeID filters from an existing SummaryMetricsFilters instance. |
| [SetPriorityFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetPriorityFilter.md) | Set Priority filters on an existing SummaryMetricsFilters instance. |
| [SetReadTypeFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetReadTypeFilter.md) | Set FileReadType filters on an existing SummaryMetricsFilters instance. |
| [SetStateFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetStateFilter.md) | Set ProcessingState filters on an existing SummaryMetricsFilters instance. |
| [SetSubsystemFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetSubsystemFilter.md) | Set AssetLoadingSubsystem filters on an existing SummaryMetricsFilters instance. |
| [SetTypeIDFilter](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetTypeIDFilter.md) | Set TypeID filters on an existing SummaryMetricsFilters instance. |
