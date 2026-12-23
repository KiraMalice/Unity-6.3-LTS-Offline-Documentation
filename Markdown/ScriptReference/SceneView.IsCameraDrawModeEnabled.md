---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.IsCameraDrawModeEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.IsCameraDrawModeEnabled.html"
source_sha256: 0bede0f88dfd8cfd609933b74f30d995da73dbd8b20e9620420ae2b589a7e562
---

# [SceneView](SceneView.md).IsCameraDrawModeEnabled

## Declaration

```csharp
public bool IsCameraDrawModeEnabled(SceneView.CameraMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | A [CameraMode](SceneView.CameraMode.md) to check. |

### Returns

**bool**
Returns true if the [CameraMode](SceneView.CameraMode.md) is available in this [SceneView](SceneView.md). Returns false otherwise.

### Description

Returns true if mode is enabled in the current rendering setup, including custom validators.
