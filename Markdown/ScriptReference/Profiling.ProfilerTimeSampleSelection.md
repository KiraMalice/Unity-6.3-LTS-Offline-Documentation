---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.ProfilerTimeSampleSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.ProfilerTimeSampleSelection.html"
source_sha256: e081531a52bd977073cfb57536dfe496c87646330b9572cc6c68fc0a18e01ca8
---

# ProfilerTimeSampleSelection

class in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

An object describing a selection made in a frame time sample based [Profiler module](../Manual/ProfilerWindow#modules.html).

Use [ProfilerWindow.GetFrameTimeViewSampleSelectionController](ProfilerWindow.GetFrameTimeViewSampleSelectionController.md) to get a frame time sample based Profiler module, then use [IProfilerFrameTimeViewSampleSelectionController.selection](Profiling.IProfilerFrameTimeViewSampleSelectionController-selection.md) to get an object describing the current selection.
You can create a selection object and set the current selection in a frame time sample based Profiler module via [IProfilerFrameTimeViewSampleSelectionController.SetSelection](Profiling.IProfilerFrameTimeViewSampleSelectionController.SetSelection.md).

### Properties

| Property | Description |
| --- | --- |
| [frameIndex](Profiling.ProfilerTimeSampleSelection-frameIndex.md) | The 0 based frame index. Note that the Profiler Window UI shows the frame index as n+1. |
| [markerNamePath](Profiling.ProfilerTimeSampleSelection-markerNamePath.md) | A list of the names of all ProfilerMarkers that make up the Sample Stack of this selection. Unity populates this list on a selection object if it was passed to IProfilerFrameTimeViewSampleSelectionController.SetSelection and was accepted as a valid selection. |
| [markerPathDepth](Profiling.ProfilerTimeSampleSelection-markerPathDepth.md) | A shorthand for \_markerNamePath.Count. When \_markerNamePath is null, this value is 0. |
| [rawSampleIndex](Profiling.ProfilerTimeSampleSelection-rawSampleIndex.md) | The raw index of a sample, i.e. the index as if would be used with RawFrameDataView and NOT an Item ID as it would be used with HierarchyFrameDataView. |
| [rawSampleIndices](Profiling.ProfilerTimeSampleSelection-rawSampleIndices.md) | A sample selected in Hierarchy view might correspond to multiple samples in RawFrameDataView. This is a list of all of these sample indices. |
| [sampleDisplayName](Profiling.ProfilerTimeSampleSelection-sampleDisplayName.md) | The name of the Sample as it is displayed in the Profiler Window. This might be a shorter version than the last item in \_markerNamePath. |
| [threadGroupName](Profiling.ProfilerTimeSampleSelection-threadGroupName.md) | The name of the group of the thread this sample resides in. When the thread is not part of a thread group, this value is string.empty. |
| [threadId](Profiling.ProfilerTimeSampleSelection-threadId.md) | The ID of the thread this sample resides in. |
| [threadName](Profiling.ProfilerTimeSampleSelection-threadName.md) | The name of the thread this sample resides in. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection-ctor.md) | Constructs a selection object that can be passed to IProfilerFrameTimeViewSampleSelectionController.SetSelection to change the selection. |
