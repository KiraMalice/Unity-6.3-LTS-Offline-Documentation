---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.VerticalToHorizontalFieldOfView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.VerticalToHorizontalFieldOfView.html"
source_sha256: 8c5c3686932c01c6fb6a0bbaad78df769dccffc1b64d389582a5aa57fc291c0f
---

# [Camera](Camera.md).VerticalToHorizontalFieldOfView

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static float VerticalToHorizontalFieldOfView(float verticalFieldOfView,
float aspectRatio);
```

### Parameters

| Parameter | Description |
| --- | --- |
| verticalFieldOfView | The vertical field of view value in degrees. |
| aspectRatio | The aspect ratio value used for the conversion. |

### Returns

**float**
The horizontal field of view in degrees.

### Description

Converts the vertical [field of view](../Manual/UnderstandingFrustum.md) (FOV) to the horizontal FOV, based on the value of the aspect ratio parameter.

Additional resources: [fieldOfView](Camera-fieldOfView.md), [aspect](Camera-aspect.md), [HorizontalToVerticalFieldOfView](Camera.HorizontalToVerticalFieldOfView.md), [FieldOfViewToFocalLength](Camera.FieldOfViewToFocalLength.md), [FocalLengthToFieldOfView](Camera.FocalLengthToFieldOfView.md).

```csharp
using UnityEngine;

public class DisplayFov : MonoBehaviour
{
    public Camera target;

    void OnGUI()
    {
        float verticalFOV = target.fieldOfView;
        float horizontalFOV = Camera.VerticalToHorizontalFieldOfView(verticalFOV, target.aspect);

        GUILayout.Label($"Vertical FOV : {verticalFOV} degrees");
        GUILayout.Label($"Horizontal FOV : {horizontalFOV} degrees");
    }
}
```
