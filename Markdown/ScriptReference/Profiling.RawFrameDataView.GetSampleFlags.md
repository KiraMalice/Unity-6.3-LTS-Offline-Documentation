---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleFlags.html"
source_sha256: be16b7b66b4d4dd4299c942f87cf5acf09788546a7ac6824222383134b906e86
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleFlags

## Declaration

```csharp
public Unity.Profiling.LowLevel.MarkerFlags GetSampleFlags(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**MarkerFlags**
Returns Profiler marker flags.

### Description

Gets Profiler marker flags for the specific sample.

Additional resources: [MarkerFlags](Unity.Profiling.LowLevel.MarkerFlags.md).
