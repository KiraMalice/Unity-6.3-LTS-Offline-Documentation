---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InSceneAssetUtility.CollectInSceneAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InSceneAssetUtility.CollectInSceneAssets.html"
source_sha256: e31b4b4b5aa2544ceb6c57fa5c7e7a89698a51e94c6a165b27ff0ebeb055706c
---

# [InSceneAssetUtility](InSceneAssetUtility.md).CollectInSceneAssets

## Declaration

```csharp
public static InSceneAssetInformation[] CollectInSceneAssets(GameObject[] gameObjects);
```

## Declaration

```csharp
public static InSceneAssetInformation[] CollectInSceneAssets(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObjects | The GameObjects to traverse and collect in-scene asset references for. |
| scene | The scene to traverse and collect in-scene asset references for. |

### Returns

**InSceneAssetInformation[]**
Information about the in-scene assets referenced by the provided GameObjects or the GameObjects of the provided scene.

### Description

Gets information about in-scene assets referenced by the given GameObjects or scene.

Checks the entire hierarchy of each provided GameObject or GameObjects of the provided scene, their respective child GameObjects, and components to collect all in-scene assets referenced by them.  
  
Additional resources: [InSceneAssetInformation](InSceneAssetInformation.md).
