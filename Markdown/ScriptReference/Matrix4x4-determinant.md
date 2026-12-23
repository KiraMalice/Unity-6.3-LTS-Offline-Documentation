---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4-determinant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4-determinant.html"
source_sha256: c6101f764cf34d7ed22df0a4679ed93217a028e99837613f60054011a2f15f7c
---

# [Matrix4x4](Matrix4x4.md).determinant

## Declaration

```csharp
public float determinant;
```

### Description

The determinant of the matrix. (Read Only)

You can not invert matrices with a determinant of zero.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Update()
    {
        // create a transformation matrix with scale, zero position and no rotation
        var scale = new Vector3(5,3,2);
        var matrix = Matrix4x4.TRS(Vector3.zero, Quaternion.identity, scale);

        // determinant of a scaled matrix is volume of the parallelepiped
        // formed from its axes, in this case 5*3*2=30
        Debug.Log(matrix.determinant);
    }
}
```

See [Determinant on Wikipedia](https://en.wikipedia.org/wiki/Determinant) for more details.  
  
Additional resources: [inverse](Matrix4x4-inverse.md) property, [Inverse3DAffine](Matrix4x4.Inverse3DAffine.md) method.
