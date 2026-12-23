---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.Matrix2D-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.Matrix2D-operator_multiply.html"
source_sha256: bae5199cb2bd277819d29cd1b15d3ccb01b7b7f70c8185bc33deb75b7035a0c9
---

# [Matrix2D](Unity.VectorGraphics.Matrix2D.md).operator \*

## Declaration

```csharp
public static Unity.VectorGraphics.Matrix2D operator *(Unity.VectorGraphics.Matrix2D lhs,
Unity.VectorGraphics.Matrix2D rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The left hand side matrix of the operation |
| rhs | The right hand side matrix of the operation |

### Returns

**Matrix2D**
The multiplied matrix

### Description

Multiplies two matrices.

---

## Declaration

```csharp
public static Vector2 operator *(Unity.VectorGraphics.Matrix2D lhs,
Vector2 vector);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The left hand side matrix of the operation |
| vector | The vector the matrix will be multiplied with |

### Returns

**Vector2**
The transformed vector

### Description

Transforms a Vector2 by a matrix.
