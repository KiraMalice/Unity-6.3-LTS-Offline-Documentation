---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.IsCameraDrawModeSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.IsCameraDrawModeSupported.html"
source_sha256: 352876a4a045ab26e13e2d540c45029beec370f6215e5d72143afc0cd19875e1
---

# [SceneView](SceneView.md).IsCameraDrawModeSupported

## Declaration

```csharp
public bool IsCameraDrawModeSupported(SceneView.CameraMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | A [CameraMode](SceneView.CameraMode.md) to check. |

### Returns

**bool**
Returns true if the current rendering configuration supports the [CameraMode](SceneView.CameraMode.md).

### Description

Checks if the current rendering configuration supports the [CameraMode](SceneView.CameraMode.md). The check includes custom validators.

A rendering configuration might not support a [CameraMode](SceneView.CameraMode.md) if the mode has a feature that the current render pipeline does not support. For example, if the render pipeline does not support Enlighten Realtime Global Illumination, and [CameraMode](SceneView.CameraMode.md) has a property [DrawCameraMode.RealtimeAlbedo](DrawCameraMode.RealtimeAlbedo.md), this method returns false.  
  
To register support for a draw mode feature in a custom render pipeline, use [SceneView.onValidateCameraMode](SceneView-onValidateCameraMode.md) to add a draw mode validation callback.
