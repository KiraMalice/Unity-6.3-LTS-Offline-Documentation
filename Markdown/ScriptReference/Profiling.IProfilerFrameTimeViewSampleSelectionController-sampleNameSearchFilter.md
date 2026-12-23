---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.IProfilerFrameTimeViewSampleSelectionController-sampleNameSearchFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.IProfilerFrameTimeViewSampleSelectionController-sampleNameSearchFilter.html"
source_sha256: 9f539a12e23664dcd7147712efc45a2c34d3de2d190d4b6f01aff02022d0d2e9
---

# [IProfilerFrameTimeViewSampleSelectionController](Profiling.IProfilerFrameTimeViewSampleSelectionController.md).sampleNameSearchFilter

## Declaration

```csharp
public string sampleNameSearchFilter;
```

### Description

This filters the samples displayed in Hierarchy view to only include the names that include this string.

Note: Only the Hierarchy and Raw Hierarchy views currently implement a search filter. Timeline view is not affected by setting this value. When this value is set while in Timeline view, the search is applied to a Hierarchy view as soon as it is shown again.  
  
Additional resources: [IProfilerFrameTimeViewSampleSelectionController.focusedThreadIndex](Profiling.IProfilerFrameTimeViewSampleSelectionController-focusedThreadIndex.md).
