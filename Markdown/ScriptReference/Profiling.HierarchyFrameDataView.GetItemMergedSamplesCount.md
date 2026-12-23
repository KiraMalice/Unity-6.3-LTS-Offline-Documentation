---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.html"
source_sha256: 2cad836f7fc877f22d2ffeb59575520cf989aeed1cdaf5a077201ae00eebd9eb
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesCount

## Declaration

```csharp
public int GetItemMergedSamplesCount(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |

### Returns

**int**
Returns merged samples count represented by the tree item.

### Description

Return merged samples count represented by the hierarchy item.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, multiple samples with the same name at the same hierarchy level are merged together and are represented by a single item.
