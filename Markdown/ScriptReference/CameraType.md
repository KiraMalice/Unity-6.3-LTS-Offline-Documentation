---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraType.html"
source_sha256: 53498ad21359ea02f742c5dbd1d97c5d802eb5ffbc30439f0260adfbd1602855
---

# CameraType

enumeration

## Declaration

```csharp

```

### Description

Describes different types of camera.

The Unity Editor sets the type of a camera based on what it is used for. When selecting a model asset in the project the preview in the Inspector will be rendered with a camera that has the type Preview. A camera in the Scene Hierarchy will have the type Game. The preview window shown when selecting a camera in the Scene Hierarchy is a copy of the selected camera, and will therefore have the type Game as well.

### Properties

| Property | Description |
| --- | --- |
| [Game](CameraType.Game.md) | Used to indicate a regular in-game camera. |
| [SceneView](CameraType.SceneView.md) | Used to indicate that a camera is used for rendering the Scene View in the Editor. |
| [Preview](CameraType.Preview.md) | Used to indicate a camera that is used for rendering previews in the Editor. |
| [VR](CameraType.VR.md) | Used to indicate that a camera is used for rendering VR (in edit mode) in the Editor. |
| [Reflection](CameraType.Reflection.md) | Used to indicate a camera that is used for rendering reflection probes. |
