---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gizmos.DrawSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gizmos.DrawSphere.html"
source_sha256: 855004a29877a2d33683ea6bb741a04cfa40f60b10857c7e76ef2b1341a74f1b
---

# [Gizmos](Gizmos.md).DrawSphere

## Declaration

```csharp
public static void DrawSphere(Vector3 center,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The position of the sphere to draw in world space. |
| radius | The radius of the sphere to draw in world space units. |

### Description

Draws a solid color sphere with `center` and `radius` in the Scene view.

`DrawSphere` is a method used for visual debugging in the Unity Editor. Use `DrawSphere` to render an icosphere in the Scene view. `DrawSphere` can be useful for visualizing collision areas, effect ranges, or important positions within your scene.  
  
The sphere is drawn using the current Gizmos color, which can be set using [Gizmos.color](Gizmos-color.md) before calling `DrawSphere`.
The sphere is drawn using the current Gizmos matrix, which can be set using [Gizmos.matrix](Gizmos-matrix.md) before calling `DrawSphere`.  
  
Typically, you'd use this method within [MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md) or [MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) functions in your MonoBehaviour scripts, or within a method with the [DrawGizmo](DrawGizmo.md) attribute. Like all Gizmos, it's an Editor-only tool and should not be used for game functionality. This method has no effect in the GameView or at runtime. If you want to draw similar shapes at runtime, refer to [Debug.DrawLine](Debug.DrawLine.md).  
  
The sphere respects the 3D space and perspective of the scene, including depth and occlusion by other objects. It also respects the alpha channel of the Gizmos color, allowing for semi-transparent spheres as well as the transformation of [Gizmos.matrix](Gizmos-matrix.md).

```csharp
using UnityEngine;

public class SphereGizmoExample : MonoBehaviour
{
    public float radius = 1f;
    [Range(0f, 1f)]
    public float alpha = 0.5f;

    private void OnDrawGizmos()
    {
        // Set the color with custom alpha.
        Gizmos.color = new Color(1f, 0f, 0f, alpha); // Red with custom alpha

        // Draw the sphere.
        Gizmos.DrawSphere(transform.position, radius);

        // Draw wire sphere outline.
        Gizmos.color = Color.white;
        Gizmos.DrawWireSphere(transform.position, radius);
    }
}
```

Additional resources: [MonoBehaviour.OnDrawGizmos](MonoBehaviour.OnDrawGizmos.md), [MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md), [DrawGizmo](DrawGizmo.md), [Gizmos.color](Gizmos-color.md), [Gizmos.matrix](Gizmos-matrix.md).
