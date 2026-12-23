---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetPriorityFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetPriorityFilter.html"
source_sha256: d51826286d2068b564cabf7a924477a4c25e36587751e7e6f20d2c67fe3247fb
---

# [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).SetPriorityFilter

## Declaration

```csharp
public void SetPriorityFilter(Unity.IO.LowLevel.Unsafe.Priority _priorityLevel);
```

## Declaration

```csharp
public void SetPriorityFilter(Priority[] _priorityLevels);
```

### Parameters

| Parameter | Description |
| --- | --- |
| \_priorityLevel | Priority level to filter by. Summary will include reads that had this priority level only. |
| \_priorityLevels | Array of priority levels to filter by. Summary will include reads that have any of these priority levels. |

### Description

Set Priority filters on an existing SummaryMetricsFilters instance.

This function replaces existing Priority filters on this SummaryMetricsFilters instance. Other filter settings remain unchanged.
