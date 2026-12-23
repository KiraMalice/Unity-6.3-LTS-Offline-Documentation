---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.html"
source_sha256: 4b81d8ffc71cf22affac09f87e236a3aab9918bc19f839019c1c55ae9ac9ea43
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).ItemContainsRawFrameDataViewIndex

## Declaration

```csharp
public bool ItemContainsRawFrameDataViewIndex(int id,
int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| sampleIndex | The particular profiler sample index that should be checked if it is represented by this hierarchy item. |

### Returns

**bool**
True if the sample index is represented by this hierarchy item, false if it is not.

### Description

Checks if the provided raw sample index matches any of the raw sample indices associated with this Hierarchy item identifier.

When HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName is active, Unity merges multiple samples with the same name at the same hierarchy level together in a single item.  
  
As a result of this behavior, and the hierarchical structure of the samples in *HierarchyFrameDataView*, the **Hierarchy item identifiers** that *HierarchyFrameDataView* uses, do not correspond to the **sample indices** that [RawFrameDataView](Profiling.RawFrameDataView.md) uses. To get these indices to use with [RawFrameDataView](Profiling.RawFrameDataView.md), use *GetItemRawFrameDataViewIndices*.  
  
However, if you only want to confirm that an item in the *HierarchyFrameDataView* corresponds to a particular **sample index** you can use *ItemContainsRawFrameDataViewIndex* to confirm that without the need to retrieve the entire list of **sample indices**.  
  
**Throws:**  
*System.ArgumentException* if *id* is invalid.  
  
Additional resources: [HierarchyFrameDataView.GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md), [HierarchyFrameDataView.GetItemRawFrameDataViewIndices](Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.md), [RawFrameDataView](Profiling.RawFrameDataView.md).
