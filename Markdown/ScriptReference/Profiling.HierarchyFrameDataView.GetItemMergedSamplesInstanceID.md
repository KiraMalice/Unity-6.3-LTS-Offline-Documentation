---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesInstanceID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesInstanceID.html"
source_sha256: a8f41a5bc306ed5893e99f21abb66c677ee6acf096afe566ae127e568174a589
---

**Method group is Obsolete**

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesInstanceID

## Declaration

```csharp
Obsolete 


public void GetItemMergedSamplesInstanceID(int id,
List<int> outInstanceIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outInstanceIds | List filled with InstanceID values of merged samples as a result of a method call. |

### Description

Retrieves the instanceID of the merged samples corresponding to a hierarchy item.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, multiple samples with the same name at the same hierarchy level are merged together and are represented by a single item. Respectively [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md) in this case represents an aggregated value.  
*GetItemMergedSamplesColumnData* allows to obtain values of individual samples in merged hierarchy.  
The result is written to *outInstanceIds* list which is resized if necessary.  
  
Additional resources: HierarchyFrameDataView.GetItemInstanceID.
