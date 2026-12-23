---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetTotalUnusedReservedMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetTotalUnusedReservedMemory.html"
source_sha256: ffc14d58712a8f972f7907f60b52aa7a727db35892fdc39db8ada8fc71396bed
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).GetTotalUnusedReservedMemory

## Declaration

```csharp
Obsolete 


public static uint GetTotalUnusedReservedMemory();
```

### Description

Returns the amount of reserved but not used system memory.

Unity assumes that the game will use more memory. The value of
[GetTotalUnusedReservedMemory](Profiling.Profiler.GetTotalUnusedReservedMemory.md) reports the total amount of memory
currently available.

Additional resources: [GetTotalAllocatedMemory](Profiling.Profiler.GetTotalAllocatedMemory.md), [GetTotalReservedMemory](Profiling.Profiler.GetTotalReservedMemory.md).
