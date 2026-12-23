---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetTypeIDFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.SetTypeIDFilter.html"
source_sha256: 38e2a29eb7351004cf2a61b2cdee1844cbce540f113ef4586ff74603f7a828cb
---

# [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md).SetTypeIDFilter

## Declaration

```csharp
public void SetTypeIDFilter(ulong _typeID);
```

## Declaration

```csharp
public void SetTypeIDFilter(ulong[] _typeIDs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| \_typeID | [TypeID](../Manual/ClassIDReference.md) to filter by. Summary will include reads that have this type ID only. |
| \_typeIDs | Array of [TypeIDs](../Manual/ClassIDReference.md) to filter by. Summary will include reads that have any of these Type IDs. |

### Description

Set TypeID filters on an existing SummaryMetricsFilters instance.

This function replaces existing TypeID filters on this SummaryMetricsFilters instance. Other filter settings remain unchanged.
