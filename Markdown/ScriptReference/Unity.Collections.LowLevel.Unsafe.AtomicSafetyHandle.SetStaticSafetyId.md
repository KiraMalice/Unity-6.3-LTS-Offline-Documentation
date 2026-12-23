---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetStaticSafetyId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetStaticSafetyId.html"
source_sha256: 8d640553c4920ff37224505fa227fef41285e65c70c5abaa3a24c70423e95b8d
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).SetStaticSafetyId

## Declaration

```csharp
public static void SetStaticSafetyId(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle,
int staticSafetyId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to modify. |
| staticSafetyId | The static safety ID to associate with the provided AtomicSafetyHandle. This ID must have been allocated with [NewStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.NewStaticSafetyId.md). |

### Description

Assigns a provided static safety ID to an [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).

The ID's owner type name and any custom error messages are used by the job debugger when reporting errors involving the target handle.
Additional resources: [AtomicSafetyHandle.NewStaticSafetyId](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.NewStaticSafetyId.md).
