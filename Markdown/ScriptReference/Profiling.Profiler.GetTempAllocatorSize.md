---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetTempAllocatorSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetTempAllocatorSize.html"
source_sha256: dbbda6ff79362cbd6e5abbe1d7d8afc648556aa2b8af2aafd5fd4d147e8cb2c1
---

# [Profiler](Profiling.Profiler.md).GetTempAllocatorSize

## Declaration

```csharp
public static uint GetTempAllocatorSize();
```

### Returns

**uint**
Size in bytes.

### Description

Returns the size of the temp allocator.

Size of Unity's stack-based runtime allocator used for temporary allocations.
