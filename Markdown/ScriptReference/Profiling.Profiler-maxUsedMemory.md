---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-maxUsedMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-maxUsedMemory.html"
source_sha256: bdca4382c94f6873951eec3fee8bfa96a7228f89f3ec060d66520355adbe60dd
---

# [Profiler](Profiling.Profiler.md).maxUsedMemory

## Declaration

```csharp
public static int maxUsedMemory;
```

### Description

Sets the maximum amount of memory that Profiler uses for buffering data. This property is expressed in bytes.

When Profiler is enabled, it collects data continuously and either saves the data to a file or sends it to the Editor.  
  
Depending on disk write speed or network bandwidth, Profiler may collect more data than it is able to write. If this happens, Profiler accumulates data in a ring buffer chain and stops collecting data when the total size of the buffer chain reaches the *maxUsedMemory* limit. Profiler data collection resumes when it is able to write data.  
  
By default, *maxUsedMemory* is 128MB for Players and 512MB for the Editor. You can use the **-profiler-maxusedmemory** command line argument to set the *maxUsedMemory* parameter at startup. For example, *-profiler-maxusedmemory 16777216*,  
  
Additional resources: [Profiler.enabled](Profiling.Profiler-enabled.md).
