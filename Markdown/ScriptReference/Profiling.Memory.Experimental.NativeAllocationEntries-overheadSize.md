---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.NativeAllocationEntries-overheadSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.NativeAllocationEntries-overheadSize.html"
source_sha256: fedbe04cb71ec09bb22971a00c44976bb1969b6f1ed93080a2985aa3d17bf92c
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NativeAllocationEntries](Profiling.Memory.Experimental.NativeAllocationEntries.md).overheadSize

## Declaration

```csharp
Obsolete 

public ArrayEntries<int> overheadSize;
```

### Description

An array that specifies, in bytes, how much of the memory in the returned native allocation is not part of your request. The overhead memory is used for allocation headers and other metadata describing the allocation.
