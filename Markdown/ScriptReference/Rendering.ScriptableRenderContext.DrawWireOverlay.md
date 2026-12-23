---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.DrawWireOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.DrawWireOverlay.html"
source_sha256: 1da985ff8d315f6950620c90ad994924f253fd2a9b7782486d591cbbcf45353f
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).DrawWireOverlay

## Declaration

```csharp
public void DrawWireOverlay(Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The Scene view Camera to draw the overlay for. |

### Description

Schedules the drawing of a wireframe overlay for a given Scene view Camera.

Note that `DrawWireOverlay` works only in the Unity Editor, when the [Camera.cameraType](Camera-cameraType.md) is set to [CameraType.SceneView](CameraType.SceneView.md), and the [SceneView.CameraMode.drawMode](SceneView.CameraMode-drawMode.md) is set to [DrawCameraMode.TexturedWire](DrawCameraMode.TexturedWire.md). If these conditions are not met, calling `DrawWireOverlay` has no effect.  
  
To draw gizmos on top of the wireframe overlay in your Scene view, call `DrawWireOverlay` and then call [DrawGizmos](Rendering.ScriptableRenderContext.DrawGizmos.md).
