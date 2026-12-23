---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndThrow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.CheckWriteAndThrow.html"
source_sha256: df359e35b32b19ba7bfafd20c69416513d85a1543f6a778bf3c2344d5e85b832
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).CheckWriteAndThrow

## Declaration

```csharp
public static void CheckWriteAndThrow(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Description

Check whether the referenced native container can be written to.

Throws the `InvalidOperationException` exception if the `AtomicSafetyHandle` is already destroyed or a job is currently reading or writing to the data.
