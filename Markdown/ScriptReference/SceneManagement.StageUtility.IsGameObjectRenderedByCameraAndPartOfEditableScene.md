---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.StageUtility.IsGameObjectRenderedByCameraAndPartOfEditableScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.StageUtility.IsGameObjectRenderedByCameraAndPartOfEditableScene.html"
source_sha256: aaf75830254b6442499143cf70116fcb08d9d78203bf8613fcfe7dc5e4a8472f
---

# [StageUtility](SceneManagement.StageUtility.md).IsGameObjectRenderedByCameraAndPartOfEditableScene

## Declaration

```csharp
public static bool IsGameObjectRenderedByCameraAndPartOfEditableScene(GameObject gameObject,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to check. |
| camera | The Camera to check. |

### Returns

**bool**
True if the GameObject is rendered by the camera and part of an editable scene.

### Description

Specifies whether the given Camera currently renders the given GameObject and the GameObject is also part of an editable scene.

This is not related to culling, but simply checks if the stages of the GameObject and camera respectively means that the Camera is able to render the GameObject, and additionally that the scene the GameObject is in is editable, and not part of a visible but non-editable environment.
