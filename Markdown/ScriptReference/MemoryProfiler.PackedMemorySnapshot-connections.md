---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MemoryProfiler.PackedMemorySnapshot-connections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MemoryProfiler.PackedMemorySnapshot-connections.html"
source_sha256: a87d042c1fc3bdfd63c6a1e8f8c11e4be85f0620af16581d03a6e731e97fe39c
---

**Method group is Obsolete**

# [PackedMemorySnapshot](MemoryProfiler.PackedMemorySnapshot.md).connections

## Declaration

```csharp
Obsolete 

public Connection[] connections;
```

### Description

Connections is an array of from,to pairs that describe which things are keeping which other things alive.

The indices are indices into a virtual list that first contains all the GC handles, followed by all native objects.
