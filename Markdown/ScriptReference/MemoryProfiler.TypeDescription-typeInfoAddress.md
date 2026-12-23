---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MemoryProfiler.TypeDescription-typeInfoAddress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MemoryProfiler.TypeDescription-typeInfoAddress.html"
source_sha256: b2d0cfb100449fabe910125d2e8d78a8ef74449b36fb03e43066595c078d646f
---

**Method group is Obsolete**

# [TypeDescription](MemoryProfiler.TypeDescription.md).typeInfoAddress

## Declaration

```csharp
Obsolete 

public ulong typeInfoAddress;
```

### Description

The address in memory that contains the description of this type inside the virtual machine. This can be used to match managed objects in the heap to their corresponding TypeDescription, as the first pointer of a managed object points to its type description.
