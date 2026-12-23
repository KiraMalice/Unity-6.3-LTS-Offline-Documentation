---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.ProfilerTimeSampleSelection-markerNamePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.ProfilerTimeSampleSelection-markerNamePath.html"
source_sha256: 50ce1893cac68ce60089e3665f33b220560d1b260aa3207f8ef714b13ca1cd90
---

# [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md).markerNamePath

## Declaration

```csharp
public ReadOnlyCollection<string> markerNamePath;
```

### Description

A list of the names of all [ProfilerMarkers](Unity.Profiling.ProfilerMarker.md) that make up the Sample Stack of this selection. Unity populates this list on a selection object if it was passed to [IProfilerFrameTimeViewSampleSelectionController.SetSelection](Profiling.IProfilerFrameTimeViewSampleSelectionController.SetSelection.md) and was accepted as a valid selection.
