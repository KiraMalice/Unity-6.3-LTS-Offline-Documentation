---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetTotalAllocatedMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetTotalAllocatedMemory.html"
source_sha256: b0080c74d189cfba631f55f80853bfd134b01836e021c4fe2eaa153c5ebb1e55
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).GetTotalAllocatedMemory

## Declaration

```csharp
Obsolete 


public static uint GetTotalAllocatedMemory();
```

### Description

Returns the amount of allocated and used system memory.

The game uses the amount of memory returned by [GetTotalAllocatedMemory](Profiling.Profiler.GetTotalAllocatedMemory.md).
As GameObjects are instantiated and other GameObjects loaded or created, the value
returned increases, showing that more memory is being used.  
  
Additional resources: [GetTotalUnusedReservedMemory](Profiling.Profiler.GetTotalUnusedReservedMemory.md), [GetTotalReservedMemory](Profiling.Profiler.GetTotalReservedMemory.md).
