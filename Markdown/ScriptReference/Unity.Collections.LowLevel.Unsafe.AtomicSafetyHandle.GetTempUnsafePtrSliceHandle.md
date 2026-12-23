---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempUnsafePtrSliceHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempUnsafePtrSliceHandle.html"
source_sha256: d9398e0161312f2bcf617f1cadd21ae247f59ba7d5d945a424a5676105f07cfb
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).GetTempUnsafePtrSliceHandle

## Declaration

```csharp
public static Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle GetTempUnsafePtrSliceHandle();
```

### Returns

**AtomicSafetyHandle**
A shared AtomicSafetyHandle.

### Description

Gets a single shared AtomicSafetyHandle.

For example, a shared AtomicSafetyHandle might be shared with a NativeSlice that points to stack memory.
The shared AtomicSafetyHandle is never disposed, and you can't use it in a job.
