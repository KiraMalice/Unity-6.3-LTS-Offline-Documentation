---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InSceneAssetUtility.IsInSceneAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InSceneAssetUtility.IsInSceneAsset.html"
source_sha256: 26f9092aa2e63ca75476e8f7a1a46ee0fa92b5f6846a0fc9382ebbb3cd88c931
---

# [InSceneAssetUtility](InSceneAssetUtility.md).IsInSceneAsset

## Declaration

```csharp
public static bool IsInSceneAsset(Object sourceObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceObject | The object to check. |

### Returns

**bool**
True if `sourceObject` is a an in-scene asset.

### Description

Checks if the given object is an in-scene asset.

In-scene assets are scene objects that are referenced by one or more objects in a scene and are of an asset type. Examples of asset types include, but are not limited to, [Mesh](Mesh.md), [Material](Material.md), and [ScriptableObject](ScriptableObject.md).   
  
Additional resources: [InSceneAssetUtility.CollectInSceneAssets](InSceneAssetUtility.CollectInSceneAssets.md).
