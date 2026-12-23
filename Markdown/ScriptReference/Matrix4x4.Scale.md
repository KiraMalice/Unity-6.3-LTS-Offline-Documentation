---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.Scale.html"
source_sha256: c0c8024e63114e41fef6ad2d239953b22d99237246ea60074855cb323d96783e
---

# [Matrix4x4](Matrix4x4.md).Scale

## Declaration

```csharp
public static Matrix4x4 Scale(Vector3 vector);
```

### Description

Creates a scaling matrix.

Returned matrix is such that scales along coordinate axes by a vector `v`.
The matrix looks like this:

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Vector3 scale = new Vector3(1, 2, 1);
        Matrix4x4 scaleMatrix = Matrix4x4.Scale(scale);

        Debug.Log(scaleMatrix);
    }
}
```

Additional resources: [TRS](Matrix4x4.TRS.md), [Rotate](Matrix4x4.Rotate.md), [Translate](Matrix4x4.Translate.md), [SetTRS](Matrix4x4.SetTRS.md) functions.
