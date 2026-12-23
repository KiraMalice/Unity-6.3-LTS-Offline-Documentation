---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-cullingMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-cullingMatrix.html"
source_sha256: ce2f2d57f7d7747d302d839c48076e4f241098ac998f95a7f2863c25db3a1044
---

# [Camera](Camera.md).cullingMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 cullingMatrix;
```

### Description

Sets a custom matrix for the camera to use for all culling queries.

This lasts until it is disabled by calling [ResetCullingMatrix](Camera.ResetCullingMatrix.md).  
  
A custom culling matrix can be useful in situations where multiple cameras must be culled identically in order to render effects such as reflections.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    Camera cullingCamera;

    void Awake()
    {
        cullingCamera = gameObject.AddComponent<Camera>();
        SetMainCameraCustomCullingMatrix(new Vector3(10.0f, 10.0f, 10.0f), Vector3.zero);
    }

    void SetMainCameraCustomCullingMatrix(Vector3 cameraPosition, Vector3 lookAtPosition)
    {
        transform.position = cameraPosition;
        transform.LookAt(lookAtPosition);
        Camera.main.cullingMatrix = cullingCamera.projectionMatrix * cullingCamera.worldToCameraMatrix;
    }

    void ResetMainCameraCullingMatrix()
    {
        Camera.main.ResetCullingMatrix();
    }
}
```
