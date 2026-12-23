---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4-transpose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4-transpose.html"
source_sha256: 9efcf5e75aec24efd1670a6f523cf5060ecf3dee2877d40be7421a55e4a2c484
---

# [Matrix4x4](Matrix4x4.md).transpose

## Declaration

```csharp
public Matrix4x4 transpose;
```

### Description

Returns the transpose of this matrix (Read Only).

The transposed matrix is the one that has the Matrix4x4's columns exchanged with its rows.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // You construct a Matrix4x4 by passing in four Vector4 objects
    // as being COLUMNS and not ROWS
    Matrix4x4 matrix = new Matrix4x4(
        new Vector4(1, 2, 3, 4),
        new Vector4(5, 6, 7, 8),
        new Vector4(9, 10, 11, 12),
        new Vector4(13, 14, 15, 16));


    void Start()
    {
        Debug.Log(matrix);
        // This outputs
        // 1, 5, 9, 13,
        // 2, 6, 10, 14,
        // 3, 7, 11, 15,
        // 4, 8, 12, 16


        Debug.Log(matrix.transpose);
        // This outputs
        // 1, 2, 3, 4,
        // 5, 6, 7, 8,
        // 9, 10, 11, 12,
        // 13, 14, 15, 16
    }
}
```
