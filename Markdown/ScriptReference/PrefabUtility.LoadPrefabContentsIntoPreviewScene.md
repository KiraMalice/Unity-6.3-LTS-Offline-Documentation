---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.LoadPrefabContentsIntoPreviewScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.LoadPrefabContentsIntoPreviewScene.html"
source_sha256: 0e166d584da0955410156faf9c75446c584fa5e410461001a6742309317b7808
---

# [PrefabUtility](PrefabUtility.md).LoadPrefabContentsIntoPreviewScene

## Declaration

```csharp
public static void LoadPrefabContentsIntoPreviewScene(string prefabPath,
SceneManagement.Scene scene);
```

## Declaration

```csharp
public static void LoadPrefabContentsIntoPreviewScene(string prefabPath,
SceneManagement.Scene scene,
out GameObject rootGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene to load the contents into. |
| prefabPath | The path of the Prefab Asset to load the contents of. |
| rootGameObject | The root GameObject of the loaded Prefab Asset or null if the Prefab couldn't be loaded. |

### Description

Loads a Prefab Asset at a given path into a given preview scene.

You can use this to get the content of the Prefab and modify it directly instead of going through an instance of the Prefab. This is useful for batch operations.  
  
Once you have modified the Prefab you have to write it back using [SaveAsPrefabAsset](PrefabUtility.SaveAsPrefabAsset.md). After that you can either reuse your preview scene for other purposes, or close the preview scene with [EditorSceneManager.CloseScene](SceneManagement.EditorSceneManager.CloseScene.md).
