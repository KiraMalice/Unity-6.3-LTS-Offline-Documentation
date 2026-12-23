---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.html"
source_sha256: 88c7384e7ec339e2173dc020c7c82a510d8e94431a9dd3ef966fe24bb6037e9e
---

# Matrix4x4

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A standard 4x4 transformation matrix.

A transformation matrix can perform arbitrary linear 3D transformations (i.e. translation, rotation, scale, shear etc.)
and perspective transformations using homogenous coordinates. You rarely use matrices in scripts; most
often using [Vector3](Vector3.md)s, [Quaternion](Quaternion.md)s and functionality of [Transform](Transform.md) class is more straightforward. Plain matrices are used in special cases
like setting up nonstandard camera projection.  
  
In Unity, several [Transform](Transform.md), [Camera](Camera.md), [Material](Material.md), [Graphics](Graphics.md) and [GL](GL.md) functions use Matrix4x4.  
  
Matrices in Unity are column major; i.e. the position of a transformation matrix is in the last column,
and the first three columns contain x, y, and z-axes. Data is accessed as:
`row + (column*4)`. Matrices can be
indexed like 2D arrays but note that in an expression like `mat[a, b]`, `a` refers to the row index, while `b` refers
to the column index.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // get matrix from the Transform
        var matrix = transform.localToWorldMatrix;
        // get position from the last column
        var position = new Vector3(matrix[0,3], matrix[1,3], matrix[2,3]);
        Debug.Log("Transform position from matrix is: " + position);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [identity](Matrix4x4-identity.md) | Returns the identity matrix (Read Only). |
| [zero](Matrix4x4-zero.md) | Returns a matrix with all elements set to zero (Read Only). |

### Properties

| Property | Description |
| --- | --- |
| [decomposeProjection](Matrix4x4-decomposeProjection.md) | This property takes a projection matrix and returns the six plane coordinates that define a projection frustum. |
| [determinant](Matrix4x4-determinant.md) | The determinant of the matrix. (Read Only) |
| [inverse](Matrix4x4-inverse.md) | The inverse of this matrix. (Read Only) |
| [isIdentity](Matrix4x4-isIdentity.md) | Checks whether this is an identity matrix. (Read Only) |
| [lossyScale](Matrix4x4-lossyScale.md) | Attempts to get a scale value from the matrix. (Read Only) |
| [rotation](Matrix4x4-rotation.md) | Attempts to get a rotation quaternion from this matrix. |
| [this[int,int]](Matrix4x4.Index_operator.md) | Access element at [row, column]. |
| [transpose](Matrix4x4-transpose.md) | Returns the transpose of this matrix (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [GetColumn](Matrix4x4.GetColumn.md) | Get a column of the matrix. |
| [GetPosition](Matrix4x4.GetPosition.md) | Get position vector from the matrix. |
| [GetRow](Matrix4x4.GetRow.md) | Returns a row of the matrix. |
| [MultiplyPoint](Matrix4x4.MultiplyPoint.md) | Transforms a position by this matrix (generic). |
| [MultiplyPoint3x4](Matrix4x4.MultiplyPoint3x4.md) | Transforms a position by this matrix (fast). |
| [MultiplyVector](Matrix4x4.MultiplyVector.md) | Transforms a direction by this matrix. |
| [SetColumn](Matrix4x4.SetColumn.md) | Sets a column of the matrix. |
| [SetRow](Matrix4x4.SetRow.md) | Sets a row of the matrix. |
| [SetTRS](Matrix4x4.SetTRS.md) | Sets this matrix to a translation, rotation and scaling matrix. |
| [ToString](Matrix4x4.ToString.md) | Returns a formatted string for this matrix. |
| [TransformPlane](Matrix4x4.TransformPlane.md) | Returns a plane that is transformed in space. |
| [ValidTRS](Matrix4x4.ValidTRS.md) | Checks if this matrix is a valid transform matrix. |

### Static Methods

| Method | Description |
| --- | --- |
| [Frustum](Matrix4x4.Frustum.md) | This function returns a projection matrix with viewing frustum that has a near plane defined by the coordinates that were passed in. |
| [Inverse3DAffine](Matrix4x4.Inverse3DAffine.md) | Computes the inverse of a 3D affine matrix. |
| [LookAt](Matrix4x4.LookAt.md) | Create a "look at" matrix. |
| [Ortho](Matrix4x4.Ortho.md) | Create an orthogonal projection matrix. |
| [Perspective](Matrix4x4.Perspective.md) | Create a perspective projection matrix. |
| [Rotate](Matrix4x4.Rotate.md) | Creates a rotation matrix. |
| [Scale](Matrix4x4.Scale.md) | Creates a scaling matrix. |
| [Translate](Matrix4x4.Translate.md) | Creates a translation matrix. |
| [TRS](Matrix4x4.TRS.md) | Creates a translation, rotation and scaling matrix. |

### Operators

| Operator | Description |
| --- | --- |
| [operator \*](Matrix4x4-operator_multiply.md) | Multiplies two matrices. |
