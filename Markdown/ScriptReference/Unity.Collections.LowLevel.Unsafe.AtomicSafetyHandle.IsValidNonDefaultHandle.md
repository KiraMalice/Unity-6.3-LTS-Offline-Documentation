---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsValidNonDefaultHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsValidNonDefaultHandle.html"
source_sha256: 71fe0756d46b4f943747d73b12bb006e5a26d920b490f63b3090d9363c3bd6fc
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).IsValidNonDefaultHandle

## Declaration

```csharp
public static bool IsValidNonDefaultHandle(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Returns

**bool**
`true` if the AtomicSafetyHandle has been initialized and is valid; `false` otherwise.

### Description

Checks if an AtomicSafetyHandle has been initialized and is valid.
