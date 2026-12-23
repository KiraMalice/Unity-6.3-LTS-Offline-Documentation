---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsTempMemoryHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsTempMemoryHandle.html"
source_sha256: 6f653b1a29c2640fbea14e4c654a71f90390e8ae8b792193b3f3473cd040f620
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).IsTempMemoryHandle

## Declaration

```csharp
public static bool IsTempMemoryHandle(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Returns

**bool**
True if the safety handle is the temporary memory handle for the current scope.

### Description

Checks if an AtomicSafetyHandle is the temporary memory safety handle for the active temporary memory scope.

Additional resources: [AtomicSafetyHandle.GetTempMemoryHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempMemoryHandle.md).
