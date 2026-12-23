---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ScreenToViewportPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ScreenToViewportPoint.html"
source_sha256: 209721c82ba81473077b40b7eea512a1f06fa72c24125dd61042f8faee648ea8
---

# [Camera](Camera.md).ScreenToViewportPoint

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector3 ScreenToViewportPoint(Vector3 position);
```

### Description

Transforms `position` from screen space into viewport space.

Screen space is defined in pixels. The bottom-left of the screen is (0,0); the right-top
is ([pixelWidth](Camera-pixelWidth.md),[pixelHeight](Camera-pixelHeight.md)). The z position is in world units from the camera.  
  
Viewport space is normalized and relative to the camera. The bottom-left of the camera is
(0,0); the top-right is (1,1). The z position is in world units from the camera.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        transform.position = Camera.main.ScreenToViewportPoint(Input.mousePosition);
    }
}
```
