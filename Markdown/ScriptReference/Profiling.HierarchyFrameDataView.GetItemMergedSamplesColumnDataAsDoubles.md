---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnDataAsDoubles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnDataAsDoubles.html"
source_sha256: 9f386a090613bcd256d1278c916a6340385e2fb398876d105a8c2571b6339152
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesColumnDataAsDoubles

## Declaration

```csharp
public void GetItemMergedSamplesColumnDataAsDoubles(int id,
int column,
List<double> outValues);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| column | Column identifier. |
| outValues | The merged samples for the specified hierarchy item, returned as a list of doubles. This list is resized if necessary. |

### Description

Retrieves the merged samples for a specific hierarchy item. Merged samples are returned as a list of doubles through the outValues param.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, samples with the same name, and at the same hierarchy level, are merged and represented by a single item. In this case, [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md) represents an aggregated value.  
Use *GetItemMergedSamplesColumnDataAsDoubles* to obtain double values for individual samples in a merged hierarchy.  
The resulting list of doubles is written to *outValues*. This list is resized if necessary.  
  
Additional resources: [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md), [HierarchyFrameDataView.GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md), [HierarchyFrameDataView.GetItemMergedSamplesColumnData](Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnData.md).
