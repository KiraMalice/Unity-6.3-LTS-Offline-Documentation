---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles-currentCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles-currentCamera.html"
source_sha256: 707bc5eba7e37e3e6ac51ca735f0b5963899b2868cc694523e96837f32c3ea37
---

# [Handles](Handles.md).currentCamera

## Declaration

```csharp
public static Camera currentCamera;
```

### Description

Gets or sets the camera that is currently rendering.

When set in the lifecycle of SceneView.OnGUI, Handles.currentCamera determines where 3D handles are drawn. Handles.currentCamera only sets the currently rendering camera, it does not set up the viewport. It is best practice to use [Handles.SetCamera](Handles.SetCamera.md) and not set the camera directly.
