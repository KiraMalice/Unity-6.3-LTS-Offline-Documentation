---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-usedHeapSizeLong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-usedHeapSizeLong.html"
source_sha256: 528f8e8a7e4ffd15a0d7ed3c24b8270c9af87f120019f5ddfc0c193aee74341d
---

# [Profiler](Profiling.Profiler.md).usedHeapSizeLong

## Declaration

```csharp
public static long usedHeapSizeLong;
```

### Returns

**long**
Size of the memory allocated by Unity (or 0 if the profiler is disabled).

### Description

Returns the number of bytes that Unity has allocated. This does not include bytes allocated by external libraries or drivers.
