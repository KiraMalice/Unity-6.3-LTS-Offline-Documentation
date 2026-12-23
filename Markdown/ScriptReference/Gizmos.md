---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos.html"
source_sha256: af79b937c88e79d3242a6eb2282821620b475f1b096a728b6865b3d921315250
---

# Gizmos

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Gizmos are used to give visual debugging or setup aids in the Scene view.

All gizmo drawing has to be done in either [MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md) or
[MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) functions of the script.
[MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md) is called when the Scene view or Game view is repainted. All gizmos that render in [MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md) are pickable.
[MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) is called only if the object the script is attached to is selected.  
  
Additional resources: [GizmoUtility](GizmoUtility.md).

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

Most of the provided Gizmo drawing methods accept additional transform parameters, like position and rotation. These transforms are applied on top of the currently set [Gizmos.matrix](Gizmos-matrix.md).

### Static Properties

| Property | Description |
| --- | --- |
| [color](Gizmos-color.md) | Sets the Color of the gizmos that are drawn next. |
| [exposure](Gizmos-exposure.md) | Set a texture that contains the exposure correction for LightProbe gizmos. The value is sampled from the red channel in the middle of the texture. |
| [matrix](Gizmos-matrix.md) | Sets the Matrix4x4 that the Unity Editor uses to draw Gizmos. |
| [probeSize](Gizmos-probeSize.md) | Set a scale for Light Probe gizmos. This scale will be used to render the spherical harmonic preview spheres. |

### Static Methods

| Method | Description |
| --- | --- |
| [CalculateLOD](Gizmos.CalculateLOD.md) | Determines the appropriate level of detail for a gizmo in the Scene view at a specified position with a specified radius. |
| [DrawCube](Gizmos.DrawCube.md) | Draws a solid box at center with size in the Scene view for visualization and debugging purposes. |
| [DrawFrustum](Gizmos.DrawFrustum.md) | Draws a camera frustum using the currently set Gizmos.matrix for its location and rotation. |
| [DrawGUITexture](Gizmos.DrawGUITexture.md) | Draw a texture in the Scene. |
| [DrawIcon](Gizmos.DrawIcon.md) | Draw an icon at a position in the Scene view. |
| [DrawLine](Gizmos.DrawLine.md) | Draws a line between two points in the Scene view. |
| [DrawLineList](Gizmos.DrawLineList.md) | Draws multiple lines between pairs of points. |
| [DrawLineStrip](Gizmos.DrawLineStrip.md) | Draws a line between each point in the supplied span. |
| [DrawMesh](Gizmos.DrawMesh.md) | Draws a mesh gizmo at the specified transform. |
| [DrawRay](Gizmos.DrawRay.md) | Draws a ray starting at a specified position from and extending in a given direction in the Scene view. |
| [DrawSphere](Gizmos.DrawSphere.md) | Draws a solid color sphere with center and radius in the Scene view. |
| [DrawWireCube](Gizmos.DrawWireCube.md) | Draws a wireframe box at center with size in the Scene view for visualization and debugging purposes. |
| [DrawWireMesh](Gizmos.DrawWireMesh.md) | Draws a wireframe of a mesh at the specified transform. |
| [DrawWireSphere](Gizmos.DrawWireSphere.md) | Draws a wireframe sphere with center and radius in the Scene view. |
