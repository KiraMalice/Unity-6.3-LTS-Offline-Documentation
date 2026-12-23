---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckDeallocateAndThrow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckDeallocateAndThrow.html"
source_sha256: d2247cc62036cfff1da4b761e6c4b2d1ff3ac7d76544dfa63f4c7e9430f76e66
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).CheckDeallocateAndThrow

## Declaration

```csharp
public static void CheckDeallocateAndThrow(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The  [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle .md) to check. |

### Description

Check if an AtomicSafetyHandle can be deallocated.

Throws an exception if the AtomicSafetyHandle has already been destroyed or a job is currently accessing the data.
