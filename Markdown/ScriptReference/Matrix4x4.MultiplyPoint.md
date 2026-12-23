---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.MultiplyPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.MultiplyPoint.html"
source_sha256: e6efb0d7890f7c7a40afe28a9268a0f1a1cdb64fbce70b760cce77656ba16e1b
---

# [Matrix4x4](Matrix4x4.md).MultiplyPoint

## Declaration

```csharp
public Vector3 MultiplyPoint(Vector3 point);
```

### Description

Transforms a position by this matrix (generic).

Returns a position `v` transformed by the current fully arbitrary matrix.
If the matrix is a regular 3D transformation matrix, it is much faster to
use [MultiplyPoint3x4](Matrix4x4.MultiplyPoint3x4.md) instead. `MultiplyPoint` is slower, but can handle
projective transformations as well.  
  
Additional resources: [MultiplyPoint3x4](Matrix4x4.MultiplyPoint3x4.md), [MultiplyVector](Matrix4x4.MultiplyVector.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
  void Start()
  {
    // Find our current location in the camera's projection space.
    Vector3 pt = Camera.main.projectionMatrix.MultiplyPoint(transform.position);
  }
}
```
