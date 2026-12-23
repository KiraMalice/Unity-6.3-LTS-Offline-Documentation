---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.HorizontalToVerticalFieldOfView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.HorizontalToVerticalFieldOfView.html"
source_sha256: 166b907f729808cce98d959ea42a373567f0f21a953d3ce302075131d3ef9d09
---

# [Camera](Camera.md).HorizontalToVerticalFieldOfView

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static float HorizontalToVerticalFieldOfView(float horizontalFieldOfView,
float aspectRatio);
```

### Parameters

| Parameter | Description |
| --- | --- |
| horizontalFieldOfView | The horizontal field of view value in degrees. |
| aspectRatio | The aspect ratio value used for the conversion. |

### Returns

**float**
The vertical field of view in degrees.

### Description

Converts the horizontal [field of view](../Manual/UnderstandingFrustum.md) (FOV) to the vertical FOV, based on the value of the aspect ratio parameter.

Additional resources: [fieldOfView](Camera-fieldOfView.md), [aspect](Camera-aspect.md), [VerticalToHorizontalFieldOfView](Camera.VerticalToHorizontalFieldOfView.md), [FieldOfViewToFocalLength](Camera.FieldOfViewToFocalLength.md), [FocalLengthToFieldOfView](Camera.FocalLengthToFieldOfView.md).

```csharp
using UnityEngine;

public class HorizontalFieldOfViewControl : MonoBehaviour
{
    public float horizontalFieldOfView = 60f;
    public Camera targetCamera;

    void Update()
    {
        targetCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFieldOfView, targetCamera.aspect);
    }
}
```
