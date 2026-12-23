---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetSubsystemFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetSubsystemFilter.html"
source_sha256: ea7c7c0010a2800424140737258cd770ae855e30c9e72e95b526f871233ada5c
---

# [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).SetSubsystemFilter

## Declaration

```csharp
public void SetSubsystemFilter(Unity.IO.LowLevel.Unsafe.AssetLoadingSubsystem _subsystem);
```

## Declaration

```csharp
public void SetSubsystemFilter(AssetLoadingSubsystem[] _subsystems);
```

### Parameters

| Parameter | Description |
| --- | --- |
| \_subsystem | [AssetLoadingSubsystem](Unity.IO.LowLevel.Unsafe.AssetLoadingSubsystem.md) to filter by. Summary will include reads that have this subsystem tag only. |
| \_subsystems | Array of [AssetLoadingSubsystems](Unity.IO.LowLevel.Unsafe.AssetLoadingSubsystem.md) to filter by. Summary will include reads that have any of these subsystem tags. |

### Description

Set [AssetLoadingSubsystem](Unity.IO.LowLevel.Unsafe.AssetLoadingSubsystem.md) filters on an existing SummaryMetricsFilters instance.

This function replaces existing AssetLoadingSubsystem filters on this SummaryMetricsFilters instance. Other filter settings remain unchanged.
