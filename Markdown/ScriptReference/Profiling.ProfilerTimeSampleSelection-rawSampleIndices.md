---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.ProfilerTimeSampleSelection-rawSampleIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.ProfilerTimeSampleSelection-rawSampleIndices.html"
source_sha256: 9c89fc4a459c6f1dfc5ada3f040c4431459be2aceefa05dc88504a07aa6d0a3f
---

# [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md).rawSampleIndices

## Declaration

```csharp
public ReadOnlyCollection<int> rawSampleIndices;
```

### Description

A sample selected in Hierarchy view might correspond to multiple samples in [RawFrameDataView](Profiling.RawFrameDataView.md). This is a list of all of these sample indices.

Note: When [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md) uses HierarchyFrameDataView.ViewMode.MergeSamplesWithTheSameName mode, Unity merges multiple samples with the same name at the same hierarchy level together in a single item.  
  
As a result of this behavior, and the hierarchical structure of the samples in [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md), the **Hierarchy item identifiers** that [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md) uses, do not correspond to the **sample indices** that [RawFrameDataView](Profiling.RawFrameDataView.md) uses.
When working with [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md), use [HierarchyFrameDataView.GetItemRawFrameDataViewIndices](Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.md) to get the sample indices in a format that works with [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md) and use [HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md) to check if a selected sample index corresponds to a HierarchyFrameDataView item..  
  
Additional resources: [rawSampleIndex](Profiling.ProfilerTimeSampleSelection-rawSampleIndex.md), [RawFrameDataView](Profiling.RawFrameDataView.md), [HierarchyFrameDataView.GetItemRawFrameDataViewIndices](Profiling.HierarchyFrameDataView.GetItemRawFrameDataViewIndices.md) and [HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex](Profiling.HierarchyFrameDataView.ItemContainsRawFrameDataViewIndex.md).
