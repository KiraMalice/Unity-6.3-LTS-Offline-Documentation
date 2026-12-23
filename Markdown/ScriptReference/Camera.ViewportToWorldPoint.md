---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ViewportToWorldPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ViewportToWorldPoint.html"
source_sha256: 019e115d85fa61df17ff2d9c7ce9f8202bdb2a83f418c9a89f0d649b5a4b25e5
---

# [Camera](Camera.md).ViewportToWorldPoint

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector3 ViewportToWorldPoint(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The 3d vector in Viewport space. |

### Returns

**Vector3**
The 3d vector in World space.

### Description

Transforms `position` from viewport space into world space.

Viewport space is normalized and relative to the camera. The bottom-left
of the viewport is (0,0); the top-right is (1,1). The z position is in world units from the camera.  
  
Note that [ViewportToWorldPoint](Camera.ViewportToWorldPoint.md) transforms an x-y screen position into a x-y-z position in 3D space.  
  
Provide the function with a vector where the x-y components of the vector are the screen coordinates
and the z component is the distance of the resulting plane from the camera.

```csharp
// Draw a yellow sphere at top-right corner of the near plane
// for the selected camera in the Scene view.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnDrawGizmosSelected()
    {
        Camera camera = GetComponent<Camera>();
        Vector3 p = camera.ViewportToWorldPoint(new Vector3(1, 1, camera.nearClipPlane));
        Gizmos.color = Color.yellow;
        Gizmos.DrawSphere(p, 0.1F);
    }
}
```
