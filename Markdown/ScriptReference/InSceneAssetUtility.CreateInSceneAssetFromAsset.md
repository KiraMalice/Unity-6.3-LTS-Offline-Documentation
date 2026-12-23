---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InSceneAssetUtility.CreateInSceneAssetFromAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InSceneAssetUtility.CreateInSceneAssetFromAsset.html"
source_sha256: 651a2d507b1cdb0a9bee78eb4f02d45884d339a57621d15707f5ef4862d5bf7b
---

# [InSceneAssetUtility](InSceneAssetUtility.md).CreateInSceneAssetFromAsset

## Declaration

```csharp
public static Object CreateInSceneAssetFromAsset(Object asset,
GameObject gameObjectReferencingAsset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | The persistent asset to convert to an in-scene asset. |
| gameObjectReferencingAsset | The GameObject that is referencing the asset either directly or through its children in its hierarchy. |

### Returns

**Object**
An in-scene asset object referenced by `gameObjectReferencingAsset` if successful, otherwise null.

### Description

Creates an in-scene asset object from the given project asset.

Given a project asset and a GameObject referencing it, the function clones the asset, makes it non-persistent and remaps the GameObject's references to the new in-scene asset object.  
  
Additional resources: [InSceneAssetUtility.CreateAssetFromInSceneAsset](InSceneAssetUtility.CreateAssetFromInSceneAsset.md).
