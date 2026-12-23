---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetStateFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetStateFilter.html"
source_sha256: 85e9760a5605351cbe0d4a68234369bef2123bada08044c502452b2ccdce8b31
---

# [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).SetStateFilter

## Declaration

```csharp
public void SetStateFilter(Unity.IO.LowLevel.Unsafe.ProcessingState _state);
```

## Declaration

```csharp
public void SetStateFilter(ProcessingState[] _states);
```

### Parameters

| Parameter | Description |
| --- | --- |
| \_state | [ProcessingState](Unity.IO.LowLevel.Unsafe.ProcessingState.md) to filter by. Summary will include reads that have this state only. |
| \_states | Array of [ProcessingStates](Unity.IO.LowLevel.Unsafe.ProcessingState.md) to filter by. Summary will include reads that have any of these states. |

### Description

Set [ProcessingState](Unity.IO.LowLevel.Unsafe.ProcessingState.md) filters on an existing SummaryMetricsFilters instance.

This function replaces existing ProcessingState filters on this SummaryMetricsFilters instance. Other filter settings remain unchanged.
