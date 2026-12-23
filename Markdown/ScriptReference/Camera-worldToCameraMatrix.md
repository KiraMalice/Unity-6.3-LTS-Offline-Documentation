---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-worldToCameraMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-worldToCameraMatrix.html"
source_sha256: b609cfd6f7439a10f435bd6ebadf227e04d70d278f1469a6dacfd49cdeb5efc8
---

# [Camera](Camera.md).worldToCameraMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 worldToCameraMatrix;
```

### Description

Matrix that transforms from world to camera space.

This matrix is often referred to as "view matrix" in graphics literature.  
  
Use this to calculate the Camera space position of GameObjects or to provide a custom Camera's
location that is not based on the transform.  
  
Note that camera space matches OpenGL convention: camera's forward is the negative
Z axis. This is different from Unity's convention, where forward is the positive Z
axis.  
  
If you change this matrix, the camera no longer updates its rendering based on its [Transform](Transform.md).
This lasts until you call [ResetWorldToCameraMatrix](Camera.ResetWorldToCameraMatrix.md).

```csharp
// Offsets camera's rendering from the transform's position.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector3 offset = new Vector3(0, 1, 0);
    Camera cam;

    void Start()
    {
        cam = GetComponent<Camera>();
    }

    void LateUpdate()
    {
        Vector3 camoffset = new Vector3(-offset.x, -offset.y, offset.z);
        Matrix4x4 m = Matrix4x4.TRS(camoffset, Quaternion.identity, new Vector3(1, 1, -1));
        cam.worldToCameraMatrix = m * transform.worldToLocalMatrix;
    }
}
```

Additional resources: [Matrix4x4.LookAt](Matrix4x4.LookAt.md), [CommandBuffer.SetViewMatrix](Rendering.CommandBuffer.SetViewMatrix.md).
