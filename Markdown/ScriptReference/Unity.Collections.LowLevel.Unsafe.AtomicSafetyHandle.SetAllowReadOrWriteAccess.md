---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetAllowReadOrWriteAccess.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetAllowReadOrWriteAccess.html"
source_sha256: 25e8890c81aa1a219f27b77ad91878a03891d1a72028e1b2c4e629782da0cab1
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).SetAllowReadOrWriteAccess

## Declaration

```csharp
public static void SetAllowReadOrWriteAccess(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle,
bool allowReadWriteAccess);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to set read and write access on. |
| allowReadWriteAccess | Use `false` to disallow read or write access, or `true` otherwise. |

### Description

Sets the read or write access on an AtomicSafetyHandle.

For example, when a buffer references other data that becomes invalid, then typically the only operation that can be performed safely
is to dispose of the buffer. Calling this method makes sure that any further attempts to read or write the buffer throws an exception.  
  
Additional resources: [AtomicSafetyHandle.GetAllowReadOrWriteAccess](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetAllowReadOrWriteAccess.md).
