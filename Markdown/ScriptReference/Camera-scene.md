---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-scene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-scene.html"
source_sha256: 826e706b1313a536d7660037d2a88c1977a8ab8a38b623c7c7a4ee886295d4a5
---

# [Camera](Camera.md).scene

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public SceneManagement.Scene scene;
```

### Description

If not null, the camera will only render the contents of the specified Scene.

Currently, only Scenes created by [EditorSceneManager.NewPreviewScene](SceneManagement.EditorSceneManager.NewPreviewScene.md) are supported.
