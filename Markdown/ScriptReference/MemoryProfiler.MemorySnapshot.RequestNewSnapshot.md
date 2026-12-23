---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MemoryProfiler.MemorySnapshot.RequestNewSnapshot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MemoryProfiler.MemorySnapshot.RequestNewSnapshot.html"
source_sha256: da7b377e74c126962927525716c83b3e4eef3da07ef71dc2f7e77c4f86063735
---

**Method group is Obsolete**

# [MemorySnapshot](MemoryProfiler.MemorySnapshot.md).RequestNewSnapshot

## Declaration

```csharp
Obsolete 


public static void RequestNewSnapshot();
```

### Description

Requests a new snapshot from the currently connected target of the profiler. Memory snapshots are supported on IL2CPP and Mono .NET 3.5/4.0 scripting backends, although .NET 3.5 has been deprecated as of 2018.3.
  
   
**NOTE:** Each snapshot consists of approximately one managed object per recorded managed object. Snapshots taken from the editor will contain the objects in all previous snapshots that have not yet been garbage-collected. Therefore, repeated snapshots of the editor may grow exponentially. If you no longer need an old snapshot it is therefore advisable to null all references to it and call GC.Collect() before taking another one.
