---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-fieldOfView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-fieldOfView.html"
source_sha256: 65ebf253cad1dff7c2628a9a94d35bb6be2b2e1ae2feab00cf38e5f7051df766
---

# [Camera](Camera.md).fieldOfView

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float fieldOfView;
```

### Description

The vertical field of view of the Camera, in degrees.

This is the vertical field of view; horizontal field of view depends on the viewport's aspect ratio. For for more information, see [VerticalToHorizontalFieldOfView](Camera.VerticalToHorizontalFieldOfView.md).  
  
If [Camera.orthographic](Camera-orthographic.md) is `true`, the Camera ignores `fieldOfView`.  
  
Some VR SDKs have fixed field of view values that are used for VR cameras. When VR is enabled with those SDKs, this property will always return the value from the SDK. You will see a warning logged if you attempt to set the property and the value will be ignored.  
  
If you make changes to [Camera.projectionMatrix](Camera-projectionMatrix.md), the Camera ignores `fieldOfView`. This lasts until you call [Camera.ResetProjectionMatrix](Camera.ResetProjectionMatrix.md).  
  
In the Unity Editor, this corresponds to the **Clipping Planes: Near** property in the Camera component Inspector.

```csharp
// Attach this script to an empty GameObject.
// This script creates a Slider that allows you to manipulate the Camera's field of view. Place GameObjects in the Scene to show the full effect.

using UnityEngine;

public class CameraFieldOfViewExample : MonoBehaviour
{
    // This is the field of view that the Camera has
    float m_FieldOfView;

    void Start()
    {
        // Start the Camera field of view at 60
        m_FieldOfView = 60.0f;
    }

    void Update()
    {
        // Update the camera's field of view to be the variable returning from the Slider
        Camera.main.fieldOfView = m_FieldOfView;
    }

    void OnGUI()
    {
        // Set up the maximum and minimum values the Slider can return
        float max = 150.0f;
        float min = 20.0f;

        // This Slider changes the field of view of the Camera between the minimum and maximum values
        m_FieldOfView = GUI.HorizontalSlider(new Rect(20, 20, 100, 40), m_FieldOfView, min, max);
    }
}
```
