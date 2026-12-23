---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.IProfilerFrameTimeViewSampleSelectionController-selection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.IProfilerFrameTimeViewSampleSelectionController-selection.html"
source_sha256: 154261dad8f1851ae7ea4f3effcd66d0591d43968f8275113fd2e4dede967963
---

# [IProfilerFrameTimeViewSampleSelectionController](Profiling.IProfilerFrameTimeViewSampleSelectionController.md).selection

## Declaration

```csharp
public Profiling.ProfilerTimeSampleSelection selection;
```

### Description

Get the current selection in a frame time sample based [Profiler modules](../Manual/ProfilerWindow#modules.html), such as the [CPU Usage module](../Manual/ProfilerCPU.md) and the [GPU Usage Profiler module](../Manual/ProfilerGPU.md).

When there is no active selection in this module, this vaule is null.
Additional resources: [IProfilerFrameTimeViewSampleSelectionController.SetSelection](Profiling.IProfilerFrameTimeViewSampleSelectionController.SetSelection.md), [ProfilerEditorUtility.SetSelection](Profiling.ProfilerEditorUtility.SetSelection.md) and [IProfilerFrameTimeViewSampleSelectionController.ClearSelection](Profiling.IProfilerFrameTimeViewSampleSelectionController.ClearSelection.md).
