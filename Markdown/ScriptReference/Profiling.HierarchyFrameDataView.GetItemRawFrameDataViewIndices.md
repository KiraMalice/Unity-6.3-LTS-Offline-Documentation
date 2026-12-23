---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.html"
source_sha256: 559d60f2df506d38469bfbc91c0e88e158de787962f7606575d1e0d43a18f615
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemRawFrameDataViewIndices

## Declaration

```csharp
public void GetItemRawFrameDataViewIndices(int id,
List<int> outSampleIndices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outSampleIndices | List filled with all profiler sample indices represented by the hierarchy item. |

### Description

Retrieves the raw indices of all samples associated with this Hierarchy item identifier.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, Unity merges multiple samples with the same name at the same hierarchy level together in a single item.  
  
As a result of this behavior, and the hierarchical structure of the samples in *HierarchyFrameDataView*, the **Hierarchy item identifiers** that *HierarchyFrameDataView* uses, do not correspond to the **sample indices** that [RawFrameDataView](Profiling.RawFrameDataView.md) uses. Use *GetItemRawFrameDataViewIndices* to get the sample indices in a format that works with [RawFrameDataView](Profiling.RawFrameDataView.md)  
  
The result is written to *outSampleIndices* list which is resized if necessary.  
  
If you you only want to confirm that an item in the *HierarchyFrameDataView* corresponds to a particular **sample index** you can use [HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md) instead.  
  
**Throws:**  
*System.ArgumentException* if *id* is invalid.
*System.ArgumentNullException* if *outSampleIndices* is null.  
  
Additional resources: [HierarchyFrameDataView.GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md), [HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md) [RawFrameDataView](Profiling.RawFrameDataView.md).
