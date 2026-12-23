---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Release.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Release.html"
source_sha256: 9dbf25ac57b43e731a62533b025710d9e345a8cbdfca01f69f3646334a215921
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).Release

## Declaration

```csharp
public static void Release(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to release. |

### Description

Releases a previously created AtomicSafetyHandle.

After this call, this AtomicSafetyHandle and copies of it are no longer valid. [AtomicSafetyHandle.IsHandleValid](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsHandleValid.md) returns false.  
  
You must call [AtomicSafetyHandle.CheckDeallocateAndThrow](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckDeallocateAndThrow.md) before calling Release. Don't call this method for the handle returned by
[AtomicSafetyHandle.GetTempMemoryHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempMemoryHandle.md) or [AtomicSafetyHandle.GetTempUnsafePtrSliceHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempUnsafePtrSliceHandle.md), because the lifetime of those handles is automatically managed by the engine.
