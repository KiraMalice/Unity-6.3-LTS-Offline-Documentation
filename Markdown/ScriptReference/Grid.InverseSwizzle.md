---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Grid.InverseSwizzle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Grid.InverseSwizzle.html"
source_sha256: c2598b365dd2d13d768e1c0e417d2cb36aa1854d896a7dfbff6c8042b23ffe0f
---

# [Grid](Grid.md).InverseSwizzle

## Declaration

```csharp
public static Vector3 InverseSwizzle(GridLayout.CellSwizzle swizzle,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| swizzle | Determines the rearrangement order for the inverse swizzle. |
| position | Position to inverse swizzle. |

### Returns

**Vector3**
The inversed swizzled position.

### Description

Does the inverse swizzle of the given position for given swizzle order.

Additional resources: Grid.CellSwizzle.
