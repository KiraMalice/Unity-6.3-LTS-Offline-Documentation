---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-aspect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-aspect.html"
source_sha256: 2b52e89baf530094ec6478e08b9c1de0f61c881bffae6ce4c3b459a9b46af429
---

# [Camera](Camera.md).aspect

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float aspect;
```

### Description

The aspect ratio (width divided by height).

By default the aspect ratio is automatically calculated from the screen's aspect ratio, even if the camera
is not rendering to full area.
If you modify the `aspect` ratio of the camera, the value will stay until you call camera.ResetAspect();
which resets the aspect to the screen's aspect ratio.  
  
Additional resources: [camera component](../Manual/class-Camera.md), [Screen](Screen.md) class.
