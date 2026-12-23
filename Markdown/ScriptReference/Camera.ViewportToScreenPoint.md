---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ViewportToScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ViewportToScreenPoint.html"
source_sha256: 9a46c9e61fe3100aceab4ccfe1a931e18a963993ba0adf5880ad50a216f200ed
---

# [Camera](Camera.md).ViewportToScreenPoint

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector3 ViewportToScreenPoint(Vector3 position);
```

### Description

Transforms `position` from viewport space into screen space.

Viewport space is normalized and relative to the camera. The bottom-left of the camera is
(0,0); the top-right is (1,1). The z position is in world units from the camera.  
  
Screen space is defined in pixels. The bottom-left of the screen is (0,0); the right-top
is ([pixelWidth](Camera-pixelWidth.md),[pixelHeight](Camera-pixelHeight.md)). The z position is in world units from the camera.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draw an image based on normalized view coordinates
    // rather than pixel positions.
    Texture2D bottomPanel;

    void VPToScreenPtExample()
    {
        var origin = Camera.main.ViewportToScreenPoint(new Vector3(0.25f, 0.1f, 0));
        var extent = Camera.main.ViewportToScreenPoint(new Vector3(0.5f, 0.2f, 0));

        GUI.DrawTexture(new Rect(origin.x, origin.y, extent.x, extent.y), bottomPanel);
    }
}
```
