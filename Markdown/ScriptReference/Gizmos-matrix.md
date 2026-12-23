---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos-matrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos-matrix.html"
source_sha256: 16368919df8914edef08c62ff507fc94d737d45efc9b89fe8a5bf1905909b1b0
---

# [Gizmos](Gizmos.md).matrix

## Declaration

```csharp
public static Matrix4x4 matrix;
```

### Description

Sets the [Matrix4x4](Matrix4x4.md) that the Unity Editor uses to draw [Gizmos](Gizmos.md).

The [Gizmos.matrix](Gizmos-matrix.md) stores the position, rotation and scale of the [Gizmos](Gizmos.md). By default, [Gizmos](Gizmos.md) always uses world coordinates. The default [Gizmos.matrix](Gizmos-matrix.md) transforms the world coordinates using a default identity matrix. [Transform.localToWorldMatrix](Transform-localToWorldMatrix.md) changes local coordinate space to world space.  
  
[GameObject](GameObject.md)s often use local coordinates. [Gizmos.matrix](Gizmos-matrix.md) changes these local coordinates into world coordinates to allow [Gizmos](Gizmos.md) to use them. For example, a rotating object uses local coordinates. A transfer into world coordinates happens using [Gizmos.matrix](Gizmos-matrix.md). To visualise the object, use [Gizmos.DrawCube](Gizmos.DrawCube.md). See below.  
  
To use the example to draw a red, semi-transparent, cube gizmo:  
1. Place this example script on a Cylinder at the origin.  
2. Select the Cylinder in the Hierarchy and then click the `Play` button.  
3. Next, click the `Scene` button. The gizmo should appear.  
The cylinder will rotate in `Play` mode and be seen rotating in `Scene` view.

```csharp
using UnityEngine;

public class GizmosExample : MonoBehaviour
{
    public float rotationSpeed = 50.0f;

    void OnDrawGizmosSelected()
    {
        Gizmos.color = new Color(0.75f, 0.0f, 0.0f, 0.75f);

        // Convert the local coordinate values into world
        // coordinates for the matrix transformation.
        Gizmos.matrix = transform.localToWorldMatrix;
        Gizmos.DrawCube(Vector3.zero, Vector3.one);
    }

    // Rotate the cube.
    void Update()
    {
        float zRot = rotationSpeed * Time.deltaTime;
        transform.Rotate(0.0f, 0.0f, zRot);
    }
}
```
