---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.SetTempAllocatorRequestedSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.SetTempAllocatorRequestedSize.html"
source_sha256: aaf118a02da1dc812e578a48d33996f70233369acb8e1e1b192a143002f665f9
---

# [Profiler](Profiling.Profiler.md).SetTempAllocatorRequestedSize

## Declaration

```csharp
public static bool SetTempAllocatorRequestedSize(uint size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | Size in bytes. |

### Returns

**bool**
Returns true if requested size was successfully set. Will return false if value is disallowed (too small).

### Description

Sets the size of the temp allocator.

Can be used to change the size of the stack-based runtime allocator used for temporary allocations. Raise if TempAlloc.Overflow profiler markers affect runtime performance. Lower to save peak memory used.
