---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-orthographicSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-orthographicSize.html"
source_sha256: 37702f1172bc114e8eaa2465b44512a912a807c96d00772007d8204db6af3093
---

# [Camera](Camera.md).orthographicSize

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float orthographicSize;
```

### Description

Camera's half-size when in orthographic mode.

The `orthographicSize` property defines the viewing volume of an [orthographic](Camera-orthographic.md) Camera. To edit `orthographicSize`, you must set the Camera projection to orthographic.  
  
The height of the viewing volume is (`orthographicSize` \* 2). Unity calculates the width of the viewing volume using `orthographicSize` and the camera's [aspect](Camera-aspect.md).  
  
Unity ignores `orthographicSize` if the camera is not orthographic. Use [fieldOfView](Camera-fieldOfView.md) instead.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Assign this Camera in the Inspector
    public Camera m_OrthographicCamera;
    // These are the positions and dimensions of the Camera view in the Game view
    float m_ViewPositionX, m_ViewPositionY, m_ViewWidth, m_ViewHeight;

    void Start()
    {
        // This sets the Camera view rectangle to be in the bottom corner of the screen
        m_ViewPositionX = 0;
        m_ViewPositionY = 0;

        // This sets the Camera view rectangle to be smaller so you can compare the orthographic view of this Camera with the perspective view of the Main Camera
        m_ViewWidth = 0.4f;
        m_ViewHeight = 0.4f;

        // If a Camera has been assigned in the inspector, enable orthographic mode and change the size
        if (m_OrthographicCamera)
        {
            // This enables the orthographic mode
            m_OrthographicCamera.orthographic = true;

            // Set the size of the viewing volume you'd like the orthographic Camera to pick up
            m_OrthographicCamera.orthographicSize = 5.0f;

            // Set the orthographic Camera Viewport size and position
            m_OrthographicCamera.rect = new Rect(m_ViewPositionX, m_ViewPositionY, m_ViewWidth, m_ViewHeight);
        }
    }
}
```
