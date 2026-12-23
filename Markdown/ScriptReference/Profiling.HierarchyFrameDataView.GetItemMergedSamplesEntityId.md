---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesEntityId.html"
source_sha256: 8abdb391cdfe3e6d1e0799616509db4dde3320d3d21609b926107a616ecf140b
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesEntityId

## Declaration

```csharp
public void GetItemMergedSamplesEntityId(int id,
List<EntityId> outEntityIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outEntityIds | List filled with EntityId values of merged samples as a result of a method call. |

### Description

Retrieves the EntityId of the merged samples corresponding to a hierarchy item.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, multiple samples with the same name at the same hierarchy level are merged together and are represented by a single item. Respectively [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md) in this case represents an aggregated value.  
*GetItemMergedSamplesColumnData* allows to obtain values of individual samples in merged hierarchy.  
The result is written to *outEntityIds* list which is resized if necessary.  
  
 Additional resources: [HierarchyFrameDataView.GetItemEntityId](Profiling.HierarchyFrameDataView.GetItemEntityId.md).
