---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes.GetInstantiatedLightProbesForScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes.GetInstantiatedLightProbesForScene.html"
source_sha256: a94726ab100b9a3680a4f1d982fd34ed2238429ae701a7bb68f07c9b761a4d12
---

# [LightProbes](LightProbes.md).GetInstantiatedLightProbesForScene

## Declaration

```csharp
public static LightProbes GetInstantiatedLightProbesForScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene to get the shared light probe data for. |

### Returns

**LightProbes**
The cloned light probe data for the scene.

### Description

Gets an instantiated clone of the `LightProbes` object for a specific scene.

If you modify the `LightProbes` object returned by this method, you will only affect the lighting of `scene`. Modifications will not affect assets.  
  
**Note**: This function automatically instantiates the `LightProbes` object and makes it unique to the passed scene. You need to destroy the `LightProbes` object when it's no longer needed. You can also use [Resources.UnloadUnusedAssets](Resources.UnloadUnusedAssets.md) to destroy a `LightProbes` object, which will be called automatically when you switch to a new scene.  
  
Additional resources: [LightProbes.GetSharedLightProbesForScene](LightProbes.GetSharedLightProbesForScene.md).
