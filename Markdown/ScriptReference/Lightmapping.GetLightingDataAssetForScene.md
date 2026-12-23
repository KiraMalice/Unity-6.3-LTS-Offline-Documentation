---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.GetLightingDataAssetForScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.GetLightingDataAssetForScene.html"
source_sha256: 5d41d94c87c1835c882e41a561b17f0589dd7a2d73b442293398067c501881a8
---

# [Lightmapping](Lightmapping.md).GetLightingDataAssetForScene

## Declaration

```csharp
public static LightingDataAsset GetLightingDataAssetForScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene to get the LightingDataAsset for. |

### Returns

**LightingDataAsset**
The LightingDataAsset associated with the scene.

### Description

Gets the LightingDataAsset associated with a specific scene. This method will return null if the scene has no LightingDataAsset, or the scene is invalid.

Additional resources: [Lightmapping.SetLightingDataAssetForScene](Lightmapping.SetLightingDataAssetForScene.md).
