---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.ValidateNonDefaultHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.ValidateNonDefaultHandle.html"
source_sha256: a283553cfd02780837d7033a7b5c0b82b71fbdd7333d459709152cfade67535e
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).ValidateNonDefaultHandle

## Declaration

```csharp
public static void ValidateNonDefaultHandle(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Description

Checks that the handle has been initialized, and if so, checks that it is still valid.

This is almost identical to [AtomicSafetyHandle.IsValidNonDefaultHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsValidNonDefaultHandle.md), except that if the AtomicSafetyHandle has been initialized
but isn't valid, then an `ObjectDisposedException` is thrown instead of returning `false`.  
  
If the handle hasn't been initialized, then this method does nothing. Use [AtomicSafetyHandle.IsDefaultValue](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsDefaultValue.md) to check whether a handle is uninitialized.
