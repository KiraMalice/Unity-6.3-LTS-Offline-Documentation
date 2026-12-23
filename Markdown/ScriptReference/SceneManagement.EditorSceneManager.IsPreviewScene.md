---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.IsPreviewScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.IsPreviewScene.html"
source_sha256: e7a7da9b56571eee043a691c51afd02f2bc9851c45e6ccf9f0bf9673b2f80ff2
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).IsPreviewScene

## Declaration

```csharp
public static bool IsPreviewScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene to check. |

### Returns

**bool**
Returns true if the scene is a preview scene.

### Description

Checks whether a scene is a preview scene.

A preview scene is an Editor-only scene that isn't displayed in the Hierarchy window. You can use preview scenes for tooling that needs to access GameObjects but where the scene shouldn't be displayed in the Hierarchy. Examples of preview scenes are the preview area in the bottom of the Inspector, and the scene used when editing a prefab in Prefab Mode.
