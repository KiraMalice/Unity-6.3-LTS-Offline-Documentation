---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-cameraType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-cameraType.html"
source_sha256: a0e48aa97b81e197616c90cfbd2c0aa218e468d5bab88f1479d9877f47957c23
---

# [Camera](Camera.md).cameraType

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public CameraType cameraType;
```

### Description

Identifies what kind of camera this is, using the [CameraType](CameraType.md) enum.

Regular cameras in your scene have a value of [CameraType.Game](CameraType.Game.md), both at runtime and in the Unity Editor. Cameras that render different parts of the Unity Editor have other values; for example, cameras that render the Scene view have a value of [CameraType.SceneView](CameraType.SceneView.md).  
  
This is useful in the Scriptable Render Pipeline, where you can define different rendering behavior for Unity Editor cameras as well as cameras in your scene.  
  
Additional resources: [CameraType](CameraType.md)
