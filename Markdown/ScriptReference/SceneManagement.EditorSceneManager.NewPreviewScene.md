---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.NewPreviewScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.NewPreviewScene.html"
source_sha256: 409ac368406703532600aedec1a9dae58dbfb91261b53ddf5f283bf28d855efa
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).NewPreviewScene

## Declaration

```csharp
public static SceneManagement.Scene NewPreviewScene();
```

### Returns

**Scene**
The new preview scene.

### Description

Creates a new preview scene.

A preview scene is an Editor-only scene that isn't displayed in the Hierarchy window. You can use this method for tooling that needs to access GameObjects but where the scene shouldn't be displayed in the Hierarchy. Examples of preview scenes are the preview area in the bottom of the Inspector, and the scene used when editing a prefab in Prefab Mode.
Any object added to a preview scene is only rendered in that scene. You must destroy the preview scene using [ClosePreviewScene](SceneManagement.EditorSceneManager.ClosePreviewScene.md) to prevent leaking scenes.  
  
Additional resources: [ClosePreviewScene](SceneManagement.EditorSceneManager.ClosePreviewScene.md), [OpenPreviewScene](SceneManagement.EditorSceneManager.OpenPreviewScene.md).
