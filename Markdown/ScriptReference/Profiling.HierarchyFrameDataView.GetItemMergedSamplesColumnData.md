---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnData.html"
source_sha256: 67c623559d115ae0070ae35062d3961e73a719acbf7140e8fefb13433d28ca79
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesColumnData

## Declaration

```csharp
public void GetItemMergedSamplesColumnData(int id,
int column,
List<string> outStrings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| column | Column identifier. |
| outStrings | List filled with values of merged samples as a result of a method call. |

### Description

Use to retrieve a values of merged samples of a hierarchy item.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, multiple samples with the same name at the same hierarchy level are merged together and are represented by a single item. Respectively [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md) in this case represents an aggregated value.  
*GetItemMergedSamplesColumnData* allows to obtain values of individual samples in merged hierarchy.  
The result is written to *outStrings* list which is resized if necessary.  
  
Additional resources: [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md), [HierarchyFrameDataView.GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md).
