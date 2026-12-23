---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Name.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.Name.html"
source_sha256: 99e606400e5f34d108a600b144a22f3fef5a4f803939f756a30d95c83142a274
---

# [ProfilerRecorderDescription](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.md).Name

## Declaration

```csharp
public string Name;
```

### Description

The name of the Profiler metric.

**Note:**
Accessing this property allocates a new managed string on every access, which contributes to GC allocated memory. As such, this might slow down the performance of your application.
