---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.ToArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.ToArray.html"
source_sha256: 570b8b431332f67d9e34e32f25b3dffef831e74904f981d34f01eaa8a6977b2a
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).ToArray

## Declaration

```csharp
public ProfilerRecorderSample[] ToArray();
```

### Description

Use to convert collected samples to an array.

**Note:**
Accessing this method allocates a new managed array on every access, which contributes to GC allocated memory. As such, this might slow down the performance of your application.
