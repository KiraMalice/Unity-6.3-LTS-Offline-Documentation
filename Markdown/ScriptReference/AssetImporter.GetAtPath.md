---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.GetAtPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.GetAtPath.html"
source_sha256: 08caaf0fb00a79f2d6839811ed7d6b8ba9011bbc42c25cf9f192b034ac993494
---

# [AssetImporter](AssetImporter.md).GetAtPath

## Declaration

```csharp
public static AssetImporter GetAtPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The project-relative path of the asset to find the asset importer for. |

### Returns

**AssetImporter**
The `AssetImporter` for the given asset path, or `null` if the asset doesn't exist.

### Description

Retrieves the asset importer for the asset at `path`.

Additional resources: [ModelImporter](ModelImporter.md), [TextureImporter](TextureImporter.md), [AudioImporter](AudioImporter.md).

```csharp
using UnityEngine;
using UnityEditor;
public class GetAtPathExample
{
    [MenuItem("Tools/GetAtPathExample")]
    static void Example()
    {
        //Get AssetImporter for a specific asset
        var importer = AssetImporter.GetAtPath("Path/To/Your/Asset");
        
        //Set AssetBundleName
        importer.assetBundleName = "new_asset_pack_bundle_name";
        Debug.Log($"Set AssetBundleName to: {importer.assetBundleName} for: {importer.assetPath}");
    }
}
```
