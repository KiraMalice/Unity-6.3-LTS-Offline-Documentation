---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetMarkerFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetMarkerFlags.html"
source_sha256: c4197b7cf779da64a9c88c08e2fcf55d5eec343c84c64ab5f3005f88e687d168
---

# [FrameDataView](Profiling.FrameDataView.md).GetMarkerFlags

## Declaration

```csharp
public Unity.Profiling.LowLevel.MarkerFlags GetMarkerFlags(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**MarkerFlags**
Returns Profiler marker flags.

### Description

Gets Profiler marker flags for the specific marker identifier.

**Throws:**
  
*System.ArgumentException* if *markerId* is invalid.  
  
Additional resources: [GetMarkerId](Profiling.FrameDataView.GetMarkerId.md), [MarkerFlags](Unity.Profiling.LowLevel.MarkerFlags.md).
