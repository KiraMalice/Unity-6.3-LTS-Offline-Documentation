---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.WorldToScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.WorldToScreenPoint.html"
source_sha256: edd482e0a7436d6246df970972f5d47ab423150e062b0047fa1a69e1a11e43b2
---

# [Camera](Camera.md).WorldToScreenPoint

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector3 WorldToScreenPoint(Vector3 position);
```

## Declaration

```csharp
public Vector3 WorldToScreenPoint(Vector3 position,
Camera.MonoOrStereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | A 3D point in world space. |
| eye | Optional argument that can be used to specify which eye transform to use. Default is Mono. |

### Description

Transforms `position` from world space into screen space.

Screen space is defined in pixels. The lower left pixel of the screen is (0,0). The upper right pixel of the screen is (screen width in pixels - 1, screen height in pixels - 1).  
  
The z coordinate is the distance from the camera in world units.  
  
If `position` is outside the Camera's viewing volume, Unity returns a screen position that's off-screen.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform target;
    Camera cam;

    void Start()
    {
        cam = GetComponent<Camera>();
    }

    void Update()
    {
        Vector3 screenPos = cam.WorldToScreenPoint(target.position);
        Debug.Log("target is " + screenPos.x + " pixels from the left");
    }
}
```
