---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.WorldToViewportPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.WorldToViewportPoint.html"
source_sha256: 00f8ea199bc45b76042c4b15721c5d60eb5baa9c33c8a0d31147a13f7a8d81fe
---

# [Camera](Camera.md).WorldToViewportPoint

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector3 WorldToViewportPoint(Vector3 position);
```

## Declaration

```csharp
public Vector3 WorldToViewportPoint(Vector3 position,
Camera.MonoOrStereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | A 3D point in world space. |
| eye | Optional argument that can be used to specify which eye transform to use. Default is Mono. |

### Description

Transforms `position` from world space into viewport space.

Viewport space is normalized and relative to the camera. The bottom-left of the camera is
(0,0); the top-right is (1,1). The z position is in world units from the camera.

```csharp
// Finds out whether target is on the left or right side of the screen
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
        Vector3 viewPos = cam.WorldToViewportPoint(target.position);
        if (viewPos.x > 0.5F)
            print("target is on the right side!");
        else
            print("target is on the left side!");
    }
}
```
