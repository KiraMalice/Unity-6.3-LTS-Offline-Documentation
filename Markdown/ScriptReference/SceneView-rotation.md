---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView-rotation.html"
source_sha256: 38427577104ac5ebbbf7f09e8c321ee9e9e6958745bb01722ba8659a757987aa
---

# [SceneView](SceneView.md).rotation

## Declaration

```csharp
public Quaternion rotation;
```

### Description

The direction of the [camera](SceneView-camera.md) to the [pivot](SceneView-pivot.md) of the [SceneView](SceneView.md).

Changes the Scene view direction. Use with  [pivot](SceneView-pivot.md), [size](SceneView-size.md), and  [CameraSettings.fieldOfView](SceneView.CameraSettings-fieldOfView.md) to calculate camera transformation. Use the camera [LookAt](SceneView.LookAt.md) to animate the transition.
