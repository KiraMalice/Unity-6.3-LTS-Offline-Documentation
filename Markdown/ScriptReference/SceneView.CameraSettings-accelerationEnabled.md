---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.CameraSettings-accelerationEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.CameraSettings-accelerationEnabled.html"
source_sha256: dac2deec789734434460923e96c625f6c8eba762b4fa03bc00dc736d7956bc56
---

# [SceneView.CameraSettings](SceneView.CameraSettings.md).accelerationEnabled

## Declaration

```csharp
public bool accelerationEnabled;
```

### Description

Enables Camera movement acceleration in the [SceneView](SceneView.md). This makes the Camera accelerate for the duration of movement.

When acceleration is disabled, the camera moves at a constant speed based on the [speed](SceneView.CameraSettings-speed.md) value. When acceleration is enabled, the camera initially moves at a speed based on the [speed](SceneView.CameraSettings-speed.md) value, and continuously increases speed until movement stops. In both cases, if [easingEnabled](SceneView.CameraSettings-easingEnabled.md) is enabled, the speed will ease in when the camera starts moving, and ease out when it stops.  
  
With acceleration enabled, you may find it easier to move both short and long distances without needing to frequently change the [speed](SceneView.CameraSettings-speed.md) value.
