---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-depth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-depth.html"
source_sha256: cb34fb1a0f985878eee03cf5e98e1a44e530e8eb64905792c4f7e632e4ff84d8
---

# [Camera](Camera.md).depth

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float depth;
```

### Description

Camera's depth in the camera rendering order.

Cameras with lower depth are rendered before cameras with higher depth.  
  
Use this to control the order in which cameras are drawn if you have multiple cameras and some of them don't cover the full screen.  
  
Additional resources: [camera component](../Manual/class-Camera.md), [Camera.rect](Camera-rect.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    Camera cam;

    void Start()
    {
        // Set this camera to render after the main camera
        cam.depth = Camera.main.depth + 1;
    }
}
```
