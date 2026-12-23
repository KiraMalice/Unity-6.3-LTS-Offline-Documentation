---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.AddRemap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.AddRemap.html"
source_sha256: 6f5d36b84846f3078b2c5dfc2c9b9b9ea28c8ea42af4a76c5401dc1d1c1e4df0
---

# [AssetImporter](AssetImporter.md).AddRemap

## Declaration

```csharp
public void AddRemap(AssetImporter.SourceAssetIdentifier identifier,
Object externalObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| identifier | The identifier of the sub-asset. |
| externalObject | The object to be mapped to the internal object. Can belong to another Prefab or Asset, but not the Asset that is being changed. |

### Description

Map a sub-asset from an imported asset (such as an FBX file) to an external Asset of the same type.

Apply changes by writing the metadata and reimporting the Asset. Instances of the Asset automatically use the mapped object once you have reimported the Asset.  
  
If the type of the external asset does not match the type of the sub-asset, or if the reference is null, instances of the Asset will continue to use the internal asset without producing an error.

```csharp
using UnityEngine;
using UnityEditor;

public class Extractor
{
    public static void ExtractFromAsset(Object subAsset, string destinationPath)
    {
        string assetPath = AssetDatabase.GetAssetPath(subAsset);

        var clone = Object.Instantiate(subAsset);
        AssetDatabase.CreateAsset(clone, destinationPath);

        var assetImporter = AssetImporter.GetAtPath(assetPath);
        assetImporter.AddRemap(new AssetImporter.SourceAssetIdentifier(subAsset), clone);

        AssetDatabase.WriteImportSettingsIfDirty(assetPath);
        AssetDatabase.ImportAsset(assetPath, ImportAssetOptions.ForceUpdate);
    }
}
```

Additional resources: [AssetImporter.RemoveRemap](AssetImporter.RemoveRemap.md).
