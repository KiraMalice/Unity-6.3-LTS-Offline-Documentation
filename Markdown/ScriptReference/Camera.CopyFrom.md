---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.CopyFrom.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.CopyFrom.html"
source_sha256: a7f8e88715b814a551bc6723542f055a174798e872826f902a3c4238888781d3
---

# [Camera](Camera.md).CopyFrom

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void CopyFrom(Camera other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Copy camera settings to the other camera. |

### Description

Makes this camera's settings match other camera.

This will copy all camera's variables (field of view, clear flags, culling mask, ...) from the other
camera. It will also set this camera's transform to match the other camera, as well as this camera's
layer to match the layer of the other camera.  
  
This can be useful if you want one camera to match the other camera's setup, when doing custom
rendering effects. For example when using [RenderWithShader](Camera.RenderWithShader.md).

```csharp
// Two cameras.  One based on the Main Camera and the other on a new camera that takes over.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Camera cam;

    void Start()
    {
        // Set the current camera's settings from the main Scene camera
        cam.CopyFrom(Camera.main);
    }
}
```
