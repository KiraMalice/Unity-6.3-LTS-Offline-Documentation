---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Create.html"
source_sha256: b981d07095cda3bafeb357d4b9baf8e2291ccd4ffa9735198a8418a5ead6c269
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).Create

## Declaration

```csharp
public static Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle Create();
```

### Returns

**AtomicSafetyHandle**
The newly created AtomicSafetyHandle.

### Description

Creates a new AtomicSafetyHandle.

If the memory associated with this NativeContainer is allocated using [Allocator.Temp](Unity.Collections.Allocator.Temp.md), then use [AtomicSafetyHandle.GetTempMemoryHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempMemoryHandle.md) instead of this method.  
  
Additional resources: [AtomicSafetyHandle.Release](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Release.md).
