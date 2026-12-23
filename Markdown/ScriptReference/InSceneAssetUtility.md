---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InSceneAssetUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InSceneAssetUtility.html"
source_sha256: 4051397b27e51e8eff51edec40ef91eaf23dbf874a861116ad747c65f2ccc376
---

# InSceneAssetUtility

class in
UnityEditor

## Declaration

```csharp

```

### Description

Provides methods related to in-scene assets.

In-scene assets are scene objects that are referenced by one or more objects in a scene and are of an asset type. Examples of asset types include, but are not limited to, [Mesh](Mesh.md), [Material](Material.md), and [ScriptableObject](ScriptableObject.md). If in-scene assets are not converted to project assets (with [AssetDatabase.CreateAsset](AssetDatabase.CreateAsset.md), for example), they are serialized inside scene files. This can cause unwanted increases in the scene file size. `InSceneAssetUtility` provides methods to identify and manage such objects.

### Static Methods

| Method | Description |
| --- | --- |
| [CollectInSceneAssets](InSceneAssetUtility.CollectInSceneAssets.md) | Gets information about in-scene assets referenced by the given GameObjects or scene. |
| [CreateAssetFromInSceneAsset](InSceneAssetUtility.CreateAssetFromInSceneAsset.md) | Creates a project asset from the given in-scene asset and saves it at the provided file path. |
| [CreateInSceneAssetFromAsset](InSceneAssetUtility.CreateInSceneAssetFromAsset.md) | Creates an in-scene asset object from the given project asset. |
| [IsInSceneAsset](InSceneAssetUtility.IsInSceneAsset.md) | Checks if the given object is an in-scene asset. |
