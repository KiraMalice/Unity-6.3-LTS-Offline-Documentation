---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsDefaultValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsDefaultValue.html"
source_sha256: 96b17c1ed00119edd6608fa911723ba32805e476c0a3e22e85a06f54554a7df7
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).IsDefaultValue

## Declaration

```csharp
public static bool IsDefaultValue(ref Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The AtomicSafetyHandle to check. |

### Returns

**bool**
`true` if the AtomicSafetyHandle hasn't been initialized and still has its default value; `false` otherwise.

### Description

Checks if an AtomicSafetyHandle has its default value.

An AtomicSafetyHandle still has its default value if it hasn't been initialized by being assigned or passed to [AtomicSafetyHandle.Create](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Create.md).
By default, an AtomicSafetyHandle variable isn't initialized, which means it doesn't reference any central record and doesn't have a stored a version number.
This changes when you pass the variable to [AtomicSafetyHandle.Create](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.Create.md), or when you assign it from an existing initialized AtomicSafetyHandle.
