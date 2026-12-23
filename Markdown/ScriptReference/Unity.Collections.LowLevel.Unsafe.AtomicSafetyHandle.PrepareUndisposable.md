---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.PrepareUndisposable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.PrepareUndisposable.html"
source_sha256: d865fd8236457daaa97902b2e41c79650cebfc9c28ee2de7c370f62eb44b35a7
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).PrepareUndisposable

## Declaration

```csharp
public static void PrepareUndisposable(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to mark. |

### Description

Marks an AtomicSafetyHandle so that it can't be disposed of.
