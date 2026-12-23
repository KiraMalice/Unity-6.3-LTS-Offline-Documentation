---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Grid.Swizzle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Grid.Swizzle.html"
source_sha256: 159c23ca2579b8a9b27844062ab5bfcfdefcaf86e2583aee5729405c1969c923
---

# [Grid](Grid.md).Swizzle

## Declaration

```csharp
public static Vector3 Swizzle(GridLayout.CellSwizzle swizzle,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| swizzle | Determines the rearrangement order for the swizzle. |
| position | Position to swizzle. |

### Returns

**Vector3**
The swizzled position.

### Description

Swizzles the given position with the given swizzle order.

Additional resources: Grid.CellSwizzle.
