---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.OpenPreviewScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.OpenPreviewScene.html"
source_sha256: 712091544ad76e224130c3d0134ef819cc537c06c9e39260c8cbea0b3ca53392
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).OpenPreviewScene

## Declaration

```csharp
public static SceneManagement.Scene OpenPreviewScene(string scenePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenePath | Scene file to open. |

### Returns

**Scene**
The created preview Scene.

### Description

Opens a Scene Asset in a preview Scene.

You can use this function for tooling that needs to access GameObjects but where the scene should not be displayed in the Hierarchy.
Make sure to call [ClosePreviewScene](SceneManagement.EditorSceneManager.ClosePreviewScene.md) to prevent leaking scenes.  
  
Additional resources: [NewPreviewScene](SceneManagement.EditorSceneManager.NewPreviewScene.md), [ClosePreviewScene](SceneManagement.EditorSceneManager.ClosePreviewScene.md).

```csharp
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class TestOpenAsPreviewScene
{
    [MenuItem("Assets/Scene Root Names")]
    static void OpenContextClickedSceneInAPreviewScene()
    {
        SceneAsset sceneAsset = Selection.activeObject as SceneAsset;
        if (sceneAsset == null)
        {
            Debug.Log("Context click on a Scene Asset file");
            return;
        }

        var assetPath = AssetDatabase.GetAssetPath(sceneAsset);
        var scene = EditorSceneManager.OpenPreviewScene(assetPath);
        try
        {
            var rootGameObjects = scene.GetRootGameObjects();

            Debug.Log($"Root GameObject Names (count: {rootGameObjects.Length})");
            foreach (var gameObject in rootGameObjects)
                Debug.Log(gameObject.name);
        }
        finally
        {
            EditorSceneManager.ClosePreviewScene(scene);
        }
    }
}
```
