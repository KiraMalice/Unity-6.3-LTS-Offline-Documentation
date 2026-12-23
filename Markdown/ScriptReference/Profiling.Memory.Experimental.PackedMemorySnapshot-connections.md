---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.PackedMemorySnapshot-connections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.PackedMemorySnapshot-connections.html"
source_sha256: 83341aee947b8411ba5228fe47dda2f9f20008283901ae532069cbd2f7ec5cd3
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PackedMemorySnapshot](Profiling.Memory.Experimental.PackedMemorySnapshot.md).connections

## Declaration

```csharp
Obsolete 

public ConnectionEntries connections;
```

### Description

Connections is an array of from,to pairs that describe which things are keeping which other things alive.

The indices are indices into a virtual list that first contains all the GC handles, followed by all native objects.
