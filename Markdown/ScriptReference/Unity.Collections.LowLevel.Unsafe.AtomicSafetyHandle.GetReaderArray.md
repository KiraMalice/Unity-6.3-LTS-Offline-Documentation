---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetReaderArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetReaderArray.html"
source_sha256: d8252b6fdd65184aa4d7b89689b4fbd01fa9930ef28d4cfbf58af22ffe830d00
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).GetReaderArray

## Declaration

```csharp
public static int GetReaderArray(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle,
int maxCount,
IntPtr output);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to return readers for. |
| maxCount | The maximum number of AtomicSafetyHandles to write to the output array. |
| output | A buffer where the job handles are written. |

### Returns

**int**
The number of readers on the handle, which might be greater than the maximum count provided.

### Description

Fetches the job handles of all jobs that read from an AtomicSafetyHandle.

This is a debugging method used to produce better error messages and is not intended to be called from user code.
