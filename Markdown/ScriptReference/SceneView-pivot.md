---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView-pivot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView-pivot.html"
source_sha256: a83c59cdd1a855ea69dce4c133600d7cd89c2f312b9661d4ceb434ecf346a83f
---

# [SceneView](SceneView.md).pivot

## Declaration

```csharp
public Vector3 pivot;
```

### Description

The central point that the camera orbits within the Scene view.

Use with  [size](SceneView-size.md),  [rotation](SceneView-rotation.md), and  [CameraSettings.fieldOfView](SceneView.CameraSettings-fieldOfView.md) to calculate camera transformation. To create a smooth animation, use the camera [LookAt](SceneView.LookAt.md).
