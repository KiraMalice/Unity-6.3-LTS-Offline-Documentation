---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetTotalReservedMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetTotalReservedMemory.html"
source_sha256: 0c495ae986e8e91016002390b273310730631589e537c30ddf782a991ce11417
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).GetTotalReservedMemory

## Declaration

```csharp
Obsolete 


public static uint GetTotalReservedMemory();
```

### Description

Returns the amount of reserved system memory.

Unity requests the amount of memory that the game will use. [GetTotalReservedMemory](Profiling.Profiler.GetTotalReservedMemory.md)
is the full amount that Unity currently has. Part of this memory is used by the
game using [GetTotalAllocatedMemory](Profiling.Profiler.GetTotalAllocatedMemory.md), and the remainer is stored and
unused.  
  
Additional resources: [GetTotalAllocatedMemory](Profiling.Profiler.GetTotalAllocatedMemory.md), [GetTotalUnusedReservedMemory](Profiling.Profiler.GetTotalUnusedReservedMemory.md).
