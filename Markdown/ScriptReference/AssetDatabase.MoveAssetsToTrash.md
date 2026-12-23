---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.MoveAssetsToTrash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.MoveAssetsToTrash.html"
source_sha256: 7ffb9b90d0402b2205eac0dbc20c70e65867dfbfdd1a9de296ee4283fc31f221
---

# [AssetDatabase](AssetDatabase.md).MoveAssetsToTrash

## Declaration

```csharp
public static bool MoveAssetsToTrash(string[] paths,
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

Lets you move multiple assets or folders to trash at once with performance benefits under version control.

Paths should be relative to the project folder, for example: "Assets/MyTextures/hello.png"  
  
This should be used instead of [AssetDatabase.MoveAssetToTrash](AssetDatabase.MoveAssetToTrash.md) for performance reasons when opearating on many assets at once with active version control integration.  
  
Note that the speedup will only be present when using Asset Database v2.
Also note that files which are under version control are not guaranteed to end up in the OS trash bin as they are removed by the versin control system itself.  
  
Additional resources: [AssetDatabase.DeleteAsset](AssetDatabase.DeleteAsset.md), [AssetDatabase.MoveAssetToTrash](AssetDatabase.MoveAssetToTrash.md), [AssetDatabase.MoveAssetsToTrash](AssetDatabase.MoveAssetsToTrash.md).
