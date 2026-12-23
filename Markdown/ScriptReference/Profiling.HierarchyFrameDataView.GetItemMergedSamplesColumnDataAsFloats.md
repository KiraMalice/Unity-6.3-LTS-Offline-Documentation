---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnDataAsFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnDataAsFloats.html"
source_sha256: 15fee54bdef422bd9f75a916562976327bf0dc13f1669206fc6d90722e1fa48c
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesColumnDataAsFloats

## Declaration

```csharp
public void GetItemMergedSamplesColumnDataAsFloats(int id,
int column,
List<float> outValues);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| column | Column identifier. |
| outValues | The merged samples for the specified hierarchy item, returned as a list of floats. This list is resized if necessary. |

### Description

Retrieves the merged samples for a specific hierarchy item. Merged samples are returned as a list of floats through the outValues param.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, samples with the same name, and at the same hierarchy level, are merged and represented by a single item. In this case, [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md) represents an aggregated value.  
Use *GetItemMergedSamplesColumnDataAsFloats* to obtain float values for individual samples in a merged hierarchy.  
The resulting list of floats is written to *outValues*. This list is resized if necessary.  
  
Additional resources: [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md), [HierarchyFrameDataView.GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md), [HierarchyFrameDataView.GetItemMergedSamplesColumnData](Profiling.HierarchyFrameDataView.GetItemMergedSamplesColumnData.md).
