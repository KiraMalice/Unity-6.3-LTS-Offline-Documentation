---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Grid-cellSwizzle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Grid-cellSwizzle.html"
source_sha256: 09004434e56c5fdaa7fa95525ca5a72451ef976f2f046290f7ba5d666a162fa1
---

# [Grid](Grid.md).cellSwizzle

## Declaration

```csharp
public GridLayout.CellSwizzle cellSwizzle;
```

### Description

Cell swizzle order that the grid applies when converting cell positions to local space.

Swizzling reorders the cell axes. The default [GridLayout.CellSwizzle.XYZ](GridLayout.CellSwizzle.XYZ.md) keeps cell X, Y, and Z mapped to local X, Y, and Z. [GridLayout.CellSwizzle.XZY](GridLayout.CellSwizzle.XZY.md) swaps the Y and Z axes, which is useful for placing a 2D grid on the XZ ground plane of a 3D scene. See [CellSwizzle](GridLayout.CellSwizzle.md) for all available orders.
