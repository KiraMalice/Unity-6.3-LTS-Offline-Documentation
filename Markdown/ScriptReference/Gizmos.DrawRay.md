---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos.DrawRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos.DrawRay.html"
source_sha256: a8bf3f5bc03a1391f50572765d0c96fcfc5ff29fbcfc4470920eededdc20e519
---

# [Gizmos](Gizmos.md).DrawRay

## Declaration

```csharp
public static void DrawRay(Ray r);
```

## Declaration

```csharp
public static void DrawRay(Vector3 from,
Vector3 direction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The ray start position in world space. |
| direction | The vector in world space defining the direction and length of the ray. The magnitude of this vector determines the length of the drawn ray. |
| r | A Ray struct that contains the origin and direction of the ray to draw. |

### Description

Draws a ray starting at a specified position `from` and extending in a given `direction` in the Scene view.

`DrawRay` is a method used for visual debugging in the Unity Editor. `DrawRay` renders a line segment in the Scene view. `DrawRay` is useful for visualizing raycasts, directions, or vectors in your scene.  
  
The line is drawn using the current Gizmos color, which can be set using [Gizmos.color](Gizmos-color.md) before calling `DrawRay`.
The line is drawn using the current Gizmos matrix, which can be set using [Gizmos.matrix](Gizmos-matrix.md) before calling `DrawRay`.  
  
Typically, you'd use this method within [MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md) or [MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) functions in your MonoBehaviour scripts, or within a method with the [DrawGizmo](DrawGizmo.md) attribute. Like all Gizmos, it's an Editor-only tool and should not be used for game functionality. This method has no effect in the GameView or at runtime. If you want to draw similar shapes at runtime refer to [Debug.DrawLine](Debug.DrawLine.md).  
  
The line segment respects the 3D space and perspective of the scene, including depth and occlusion by other objects. It also respects the alpha channel of the Gizmos color, allowing for semi-transparent lines as well as the transformation of [Gizmos.matrix](Gizmos-matrix.md).

```csharp
using UnityEngine;

public class RayGizmoExample : MonoBehaviour
{
    public Vector3 direction = Vector3.forward;
    public float length = 5f;
    [Range(0f, 1f)]
    public float alpha = 0.75f;

    private void OnDrawGizmos()
    {
        // Set the color with custom alpha.
        Gizmos.color = new Color(0f, 1f, 0f, alpha); // Green with custom alpha

        // Draw the ray.
        Gizmos.DrawRay(transform.position, direction.normalized * length);

        // Draw a sphere at the end of the ray.
        Gizmos.DrawSphere(transform.position + direction.normalized * length, 0.1f);
    }
}
```

Additional resources: [MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md), [MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md), [DrawGizmo](DrawGizmo.md), [Gizmos.color](Gizmos-color.md), [Gizmos.matrix](Gizmos-matrix.md).
