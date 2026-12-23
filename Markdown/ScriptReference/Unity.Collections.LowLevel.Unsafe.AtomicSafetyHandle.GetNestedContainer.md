---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetNestedContainer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetNestedContainer.html"
source_sha256: 035bf129e03cb393ea287c7c110b7de6e25514f9532f621d623121b63db2129d
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).GetNestedContainer

## Declaration

```csharp
public static bool GetNestedContainer(Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Returns

**bool**
`true` if the given AtomicSafetyHandle is marked as a nested container; `false` otherwise.

### Description

Checks whether an AtomicSafetyHandle represents a nested container.

If the AtomicSafetyHandle is marked as a nested container, it can't be used safely in jobs.
Additional resources: [AtomicSafetyHandle.SetNestedContainer](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.SetNestedContainer.md).
