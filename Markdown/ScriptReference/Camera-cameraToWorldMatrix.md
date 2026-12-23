---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-cameraToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-cameraToWorldMatrix.html"
source_sha256: 85f7f7ff6783da27b69f68044e76dcd3aa7d3417f697b84087994e7d284329b2
---

# [Camera](Camera.md).cameraToWorldMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 cameraToWorldMatrix;
```

### Description

Matrix that transforms from camera space to world space (Read Only).

Use this to calculate where in the world a specific camera space point is.  
  
Note that camera space matches OpenGL convention: camera's forward is the negative
Z axis. This is different from Unity's convention, where forward is the positive Z
axis.

```csharp
// Draw a yellow sphere in Scene view at distance/
// units along camera's viewing direction.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float distance = -1.0F;
    void OnDrawGizmosSelected()
    {
        Matrix4x4 m = Camera.main.cameraToWorldMatrix;
        Vector3 p = m.MultiplyPoint(new Vector3(0, 0, distance));
        Gizmos.color = Color.yellow;
        Gizmos.DrawSphere(p, 0.2F);
    }
}
```
