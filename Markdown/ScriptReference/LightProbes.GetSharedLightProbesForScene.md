---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes.GetSharedLightProbesForScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes.GetSharedLightProbesForScene.html"
source_sha256: 4ea66c01dfc9817bdb6decef96525153016b39fa6386199900b07490e3561817
---

# [LightProbes](LightProbes.md).GetSharedLightProbesForScene

## Declaration

```csharp
public static LightProbes GetSharedLightProbesForScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene to get the shared light probe data for. |

### Returns

**LightProbes**
The shared light probe data for the scene.

### Description

Gets the shared `LightProbes` object for a specific scene.

Unless you need to modify an asset, it's not recommended to modify a `LightProbes` object returned by this method. You may affect all currently loaded versions of the scene, or change the light probe data stored in Lighting Data assets.
Use [LightProbes.GetInstantiatedLightProbesForScene](LightProbes.GetInstantiatedLightProbesForScene.md) instead.  
  
Additional resources: [LightProbes.GetInstantiatedLightProbesForScene](LightProbes.GetInstantiatedLightProbesForScene.md).
