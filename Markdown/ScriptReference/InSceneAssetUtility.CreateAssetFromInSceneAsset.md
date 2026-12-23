---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InSceneAssetUtility.CreateAssetFromInSceneAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InSceneAssetUtility.CreateAssetFromInSceneAsset.html"
source_sha256: ceb320d9f8eb074b8bf1db72d9afbe2da3be1fa1fe413b11a88a499cacb37f8a
---

# [InSceneAssetUtility](InSceneAssetUtility.md).CreateAssetFromInSceneAsset

## Declaration

```csharp
public static bool CreateAssetFromInSceneAsset(Object inSceneAsset,
string filePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inSceneAsset | The in-scene asset object to convert to a project asset. |
| filePath | The file path for the new asset. The path is relative to the project folder. |

### Returns

**bool**
True if the project asset was created successfully.

### Description

Creates a project asset from the given in-scene asset and saves it at the provided file path.

Any in-scene assets referenced by the provided `inSceneAsset` are saved as sub-objects of the new asset.   
  
Note that `filePath` is relative to the project folder, for example: "Assets/MyStuff/hello.mat". For more details on `filePath` requirements see [AssetDatabase.CreateAsset](AssetDatabase.CreateAsset.md).  
  
Additional resources: [InSceneAssetUtility.CreateInSceneAssetFromAsset](InSceneAssetUtility.CreateInSceneAssetFromAsset.md).
