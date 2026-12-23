---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.ProfilerTimeSampleSelection-sampleDisplayName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.ProfilerTimeSampleSelection-sampleDisplayName.html"
source_sha256: c28d2a2500260c6db86d890dbd448e681e9dedbf1e5ab742c06fa919262efa83
---

# [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md).sampleDisplayName

## Declaration

```csharp
public string sampleDisplayName;
```

### Description

The name of the Sample as it is displayed in the [Profiler Window](../Manual/ProfilerWindow.md). This might be a shorter version than the last item in [\_markerNamePath](Profiling.ProfilerTimeSampleSelection._markerNamePath.md).

The Profiler Window might shorten some Sample names, e.g. Deep Profiling samples might be stripped of the assembly parts of their name for cleaner display purposes, and Editor Only samples will be shown as *Editor Only [SampleName]*.
