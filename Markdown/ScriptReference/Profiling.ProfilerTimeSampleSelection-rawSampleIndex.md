---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.ProfilerTimeSampleSelection-rawSampleIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.ProfilerTimeSampleSelection-rawSampleIndex.html"
source_sha256: 0619a32f11dc44025fb58300e1d27427de75ba73ff31e7109c487fa19a2f68dc
---

# [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md).rawSampleIndex

## Declaration

```csharp
public int rawSampleIndex;
```

### Description

The raw index of a sample, i.e. the index as if would be used with [RawFrameDataView](Profiling.RawFrameDataView.md) and NOT an Item ID as it would be used with [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).

Note: When [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md) uses HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName mode, Unity merges multiple samples with the same name at the same hierarchy level together in a single item.  
  
As a result of this behavior, and the hierarchical structure of the samples in [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md), the **Hierarchy item identifiers** that [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md) uses, do not correspond to the **sample indices** that [RawFrameDataView](Profiling.RawFrameDataView.md) uses.
When working with [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md), use [HierarchyFrameDataView.GetItemRawFrameDataViewIndices](Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.md) to get the sample indices in a format that works with [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md) and use [HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md) to check if a selected sample index corresponds to a HierarchyFrameDataView item..  
  
Additional resources: [rawSampleIndices](Profiling.ProfilerTimeSampleSelection-rawSampleIndices.md), [RawFrameDataView](Profiling.RawFrameDataView.md), [HierarchyFrameDataView.GetItemRawFrameDataViewIndices](Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.md) and [HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md).
