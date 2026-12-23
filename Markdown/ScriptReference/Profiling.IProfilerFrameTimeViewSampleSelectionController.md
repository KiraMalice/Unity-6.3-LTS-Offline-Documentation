---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.IProfilerFrameTimeViewSampleSelectionController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.IProfilerFrameTimeViewSampleSelectionController.html"
source_sha256: e404a056133b2af2a304ade4603160947aa919e549c85c45fc6cbbed25c7623c
---

# IProfilerFrameTimeViewSampleSelectionController

interface in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

This Interface defines an [IProfilerFrameTimeViewSampleSelectionController](Profiling.IProfilerFrameTimeViewSampleSelectionController.md) object that you can use to control the selection in [Profiler modules](../Manual/ProfilerWindow#modules.html) that display timing information of Profiler samples, such as the [CPU Usage module](../Manual/ProfilerCPU.md) and the [GPU Usage Profiler module](../Manual/ProfilerGPU.md).

Use [ProfilerWindow.GetFrameTimeViewSampleSelectionController](ProfilerWindow.GetFrameTimeViewSampleSelectionController.md) to retrieve such an object.

### Properties

| Property | Description |
| --- | --- |
| [focusedThreadIndex](Profiling.IProfilerFrameTimeViewSampleSelectionController-focusedThreadIndex.md) | The index of the the thread selected to be displayed in the Profiler module. |
| [sampleNameSearchFilter](Profiling.IProfilerFrameTimeViewSampleSelectionController-sampleNameSearchFilter.md) | This filters the samples displayed in Hierarchy view to only include the names that include this string. |
| [selection](Profiling.IProfilerFrameTimeViewSampleSelectionController-selection.md) | Get the current selection in a frame time sample based Profiler modules, such as the CPU Usage module and the GPU Usage Profiler module. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearSelection](Profiling.IProfilerFrameTimeViewSampleSelectionController.ClearSelection.md) | Call this method to clear the current selection in this frame time view based Profiler module. |
| [SetSelection](Profiling.IProfilerFrameTimeViewSampleSelectionController.SetSelection.md) | Set the current selection in a frame time sample based Profiler Module, such as the CPU Usage module and the GPU Usage Profiler module. |

### Events

| Event | Description |
| --- | --- |
| [selectionChanged](Profiling.IProfilerFrameTimeViewSampleSelectionController-selectionChanged.md) | Calls the methods in its invocation list when the selection in this Profiler module changes. The first parameter contains the Profiler module the selection change occurred in, the second parameter is the new selection. |
