---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout-cellSwizzle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout-cellSwizzle.html"
source_sha256: d3cb048e564b6d183118105adfd2cd9770d42a02ed44d5d623d5de14417a8be6
---

# [GridLayout](GridLayout.md).cellSwizzle

## Declaration

```csharp
public GridLayout.CellSwizzle cellSwizzle;
```

### Description

Cell swizzle order that this layout applies when converting cell positions to local space.

Swizzling reorders the cell axes. The default [GridLayout.CellSwizzle.XYZ](GridLayout.CellSwizzle.XYZ.md) keeps cell X, Y, and Z mapped to local X, Y, and Z. [GridLayout.CellSwizzle.XZY](GridLayout.CellSwizzle.XZY.md) swaps the Y and Z axes, which is useful for placing a 2D grid on the XZ ground plane of a 3D scene. See [CellSwizzle](GridLayout.CellSwizzle.md) for all available orders.
