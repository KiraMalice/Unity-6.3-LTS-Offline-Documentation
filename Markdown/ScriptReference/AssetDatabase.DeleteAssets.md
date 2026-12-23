---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.DeleteAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.DeleteAssets.html"
source_sha256: 16ae4d4efdb6a7c17f50078a45d758b816dd8b5afda4f370579f90feb794fa25
---

# [AssetDatabase](AssetDatabase.md).DeleteAssets

## Declaration

```csharp
public static bool DeleteAssets(string[] paths,
List<string> outFailedPaths);
```

### Parameters

| Parameter | Description |
| --- | --- |
| paths | Project relative paths of the assets or folders to be deleted. |
| outFailedPaths | Project relative paths which could not be deleted. |

### Returns

**bool**
Returns true if all assets in paths have successfully been deleted, false if any of the specified paths don't exist or couldn't be removed.

### Description

Lets you delete multiple assets or folders at once with performance benefits under version control.

Paths should be relative to the project folder, for example: "Assets/MyTextures/hello.png"  
  
This should be used instead of [AssetDatabase.DeleteAsset](AssetDatabase.DeleteAsset.md) for performance reasons when opearating on many assets at once with active version control integration.  
  
Note that the speedup will only be present when using Asset Database v2.  
  
Additional resources: [AssetDatabase.DeleteAsset](AssetDatabase.DeleteAsset.md), [AssetDatabase.MoveAssetToTrash](AssetDatabase.MoveAssetToTrash.md), [AssetDatabase.MoveAssetsToTrash](AssetDatabase.MoveAssetsToTrash.md).
