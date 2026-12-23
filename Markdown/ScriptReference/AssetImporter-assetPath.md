---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter-assetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter-assetPath.html"
source_sha256: f2d9418feedb205d022c9e1fd8294d6521f20ee9045e8d117727f6b0a8b0d117
---

# [AssetImporter](AssetImporter.md).assetPath

## Declaration

```csharp
public string assetPath;
```

### Description

The path name of the asset for this importer. (Read Only)

```csharp
using UnityEngine;
using UnityEditor;
public class AssetPathExample : MonoBehaviour
{
    [MenuItem("Tools/AssetPathExample")]
    static void Example()
    {
        var importers = AndroidAssetPackImporter.GetAllImporters();
        
        foreach (var importer in importers)
        {
            var labels = new string[0];
            //Get asset path
            var path = importer.assetPath;
            //Use asset path to set labels if path contains "Icon"
            if (path.Contains("Icon"))
            {
                labels = new [] { "Icon" };
                AssetDatabase.SetLabels(AssetDatabase.LoadAssetAtPath<Object>(path), labels);
            }
        }
    }
}
```
