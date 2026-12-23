---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ViewportPointToRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ViewportPointToRay.html"
source_sha256: 5e2629e95a647298f98720fb9d58b9a12d3d31c05b40617a0335a8fed6523be6
---

# [Camera](Camera.md).ViewportPointToRay

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Ray ViewportPointToRay(Vector3 pos);
```

## Declaration

```csharp
public Ray ViewportPointToRay(Vector3 pos,
Camera.MonoOrStereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Optional argument that can be used to specify which eye transform to use. Default is Mono. |

### Description

Returns a ray going from camera through a viewport point.

Resulting ray is in world space, starting on the near plane of the camera and going through
position's (x,y) coordinates on the viewport (position.z is ignored).  
  
Viewport coordinates are normalized and relative to the camera. The bottom-left of the camera is (0,0); the top-right is (1,1).

```csharp
// Prints the name of the object camera is directly looking at
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    Camera cam;

    void Start()
    {
        cam = GetComponent<Camera>();
    }

    void Update()
    {
        Ray ray = cam.ViewportPointToRay(new Vector3(0.5F, 0.5F, 0));
        RaycastHit hit;
        if (Physics.Raycast(ray, out hit))
            print("I'm looking at " + hit.transform.name);
        else
            print("I'm looking at nothing!");
    }
}
```
