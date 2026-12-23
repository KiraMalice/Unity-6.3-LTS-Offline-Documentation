---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle-isStreamedSceneAssetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle-isStreamedSceneAssetBundle.html"
source_sha256: 9e2e34daf282563ece3ee202a4317e68cfe225fd80ca013fbd448754df7f5c69
---

# [AssetBundle](AssetBundle.md).isStreamedSceneAssetBundle

## Declaration

```csharp
public bool isStreamedSceneAssetBundle;
```

### Description

Return true if the AssetBundle contains Unity Scene files

An AssetBundle can store either Scenes or Assets, never a mix of the two.  
  
A "Streamed Scene AssetBundle" is simply a term for an AssetBundle with one or more Scenes inside it.  
  
 Additional resources: [AssetBundle.GetAllScenePaths](AssetBundle.GetAllScenePaths.md)
