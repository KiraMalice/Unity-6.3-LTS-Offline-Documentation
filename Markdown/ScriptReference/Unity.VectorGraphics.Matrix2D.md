---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.Matrix2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.Matrix2D.html"
source_sha256: 180042f177d53c5f8632398f56b797d282b310fae1e1f449f1433816667caaf1
---

# Matrix2D

struct in
Unity.VectorGraphics

## Declaration

```csharp

```

### Description

A 2x3 transformation matrix used for 2D operations.

### Static Properties

| Property | Description |
| --- | --- |
| [identity](Unity.VectorGraphics.Matrix2D-identity.md) | Returns the identity matrix (read-only). |
| [zero](Unity.VectorGraphics.Matrix2D-zero.md) | Returns a matrix with all elements set to zero (read-only). |

### Properties

| Property | Description |
| --- | --- |
| [m00](Unity.VectorGraphics.Matrix2D-m00.md) | The matrix member at (0,0) |
| [m01](Unity.VectorGraphics.Matrix2D-m01.md) | The matrix member at (0,1) |
| [m02](Unity.VectorGraphics.Matrix2D-m02.md) | The matrix member at (0,2) |
| [m10](Unity.VectorGraphics.Matrix2D-m10.md) | The matrix member at (1,0) |
| [m11](Unity.VectorGraphics.Matrix2D-m11.md) | The matrix member at (1,1) |
| [m12](Unity.VectorGraphics.Matrix2D-m12.md) | The matrix member at (1,2) |
| [this[int,int]](Unity.VectorGraphics.Matrix2D.Index_operator.md) | Access element at [row, column]. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Matrix2D](Unity.VectorGraphics.Matrix2D-ctor.md) | Initializes a Matrix2D with column vectors |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Unity.VectorGraphics.Matrix2D.Equals.md) | Checks if two matrices are equal. |
| [GetColumn](Unity.VectorGraphics.Matrix2D.GetColumn.md) | Gets a column of the matrix. |
| [GetHashCode](Unity.VectorGraphics.Matrix2D.GetHashCode.md) | Gets a hashcode of the matrix. |
| [GetRow](Unity.VectorGraphics.Matrix2D.GetRow.md) | Gets a row of the matrix. |
| [Inverse](Unity.VectorGraphics.Matrix2D.Inverse.md) | Computes the inverse of the matrix. |
| [MultiplyPoint](Unity.VectorGraphics.Matrix2D.MultiplyPoint.md) | Transforms a position by this matrix (effectively by 2x3). |
| [MultiplyVector](Unity.VectorGraphics.Matrix2D.MultiplyVector.md) | Transforms a direction by this matrix. |
| [SetColumn](Unity.VectorGraphics.Matrix2D.SetColumn.md) | Sets a column of the matrix. |
| [SetRow](Unity.VectorGraphics.Matrix2D.SetRow.md) | Sets a row of the matrix. |
| [ToString](Unity.VectorGraphics.Matrix2D.ToString.md) | Returns a string representation of the matrix. |

### Static Methods

| Method | Description |
| --- | --- |
| [RotateLH](Unity.VectorGraphics.Matrix2D.RotateLH.md) | Creates a left-hand side rotation matrix. |
| [RotateRH](Unity.VectorGraphics.Matrix2D.RotateRH.md) | Creates a right-hand side rotation matrix. |
| [Scale](Unity.VectorGraphics.Matrix2D.Scale.md) | Creates a scaling matrix. |
| [SkewX](Unity.VectorGraphics.Matrix2D.SkewX.md) | Creates a skew matrix on X. |
| [SkewY](Unity.VectorGraphics.Matrix2D.SkewY.md) | Creates a skew matrix on U. |
| [Translate](Unity.VectorGraphics.Matrix2D.Translate.md) | Creates a translation matrix. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Unity.VectorGraphics.Matrix2D-operator_ne.md) | Checks if two matrices are not equal. |
| [operator \*](Unity.VectorGraphics.Matrix2D-operator_multiply.md) | Multiplies two matrices. |
| [operator ==](Unity.VectorGraphics.Matrix2D-operator_eq.md) | Checks if two matrices are equal. |
