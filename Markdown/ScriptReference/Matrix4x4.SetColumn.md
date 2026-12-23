---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.SetColumn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.SetColumn.html"
source_sha256: 2efade22c8b6a05f45f05d909d32490e66a8550577c024e2a2123dbdc085dfff
---

# [Matrix4x4](Matrix4x4.md).SetColumn

## Declaration

```csharp
public void SetColumn(int index,
Vector4 column);
```

### Description

Sets a column of the matrix.

You use this to build transformation matrices using right, up and forward vectors:

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // build a matrix from a transform.
    Matrix4x4 matrix = new Matrix4x4();

    /// Build a matrix from a transform.
    void Start()
    {
        matrix.SetColumn(0, transform.right);
        matrix.SetColumn(1, transform.up);
        matrix.SetColumn(2, transform.forward);
        var p = transform.position;
        matrix.SetColumn(3, new Vector4(p.x, p.y, p.z, 1));
    }
}
```

The i-th column is set from `v`. `i` must be from 0 to 3 inclusive.  
  
Additional resources: [GetColumn](Matrix4x4.GetColumn.md).
