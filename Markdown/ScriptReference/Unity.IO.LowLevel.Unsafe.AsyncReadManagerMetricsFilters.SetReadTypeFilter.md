---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetReadTypeFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetReadTypeFilter.html"
source_sha256: f7b541ffc711a910f356417592908d721a9738f9732f26435433dab845ae218a
---

# [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).SetReadTypeFilter

## Declaration

```csharp
public void SetReadTypeFilter(Unity.IO.LowLevel.Unsafe.FileReadType _readType);
```

## Declaration

```csharp
public void SetReadTypeFilter(FileReadType[] _readTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| \_readType | [FileReadType](Unity.IO.LowLevel.Unsafe.FileReadType.md) to filter by. Summary will include reads that had this read type only. |
| \_readTypes | Array of [FileReadTypes](Unity.IO.LowLevel.Unsafe.FileReadType.md) to filter by. Summary will include reads that have any of these read types. |

### Description

Set [FileReadType](Unity.IO.LowLevel.Unsafe.FileReadType.md) filters on an existing SummaryMetricsFilters instance.

This function replaces existing ReadType filters on this SummaryMetricsFilters instance. Other filter settings remain unchanged.
