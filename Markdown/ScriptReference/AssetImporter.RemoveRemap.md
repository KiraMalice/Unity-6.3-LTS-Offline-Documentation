---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.RemoveRemap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.RemoveRemap.html"
source_sha256: fcafb395a1360084b442f552c44312192b89e3b63e1b4a4c16f45435fb5d089c
---

# [AssetImporter](AssetImporter.md).RemoveRemap

## Declaration

```csharp
public bool RemoveRemap(AssetImporter.SourceAssetIdentifier identifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| identifier | The identifier of the sub-asset. |

### Returns

**bool**
Returns true if an element was removed, otherwise false.

### Description

Removes an item from the map of external objects.

Apply changes by writing the metadata and reimporting the Asset.  
  
The external Asset referenced in the map is not affected in any way by this method.

```csharp
using UnityEngine;
using UnityEditor;

public class Extractor
{
    public static void RemoveExternalObjectMapping(string assetPath, AssetImporter.SourceAssetIdentifier subAssetIdentifier)
    {
        var assetImporter = AssetImporter.GetAtPath(assetPath);
        assetImporter.RemoveRemap(subAssetIdentifier);

        AssetDatabase.WriteImportSettingsIfDirty(assetPath);
        AssetDatabase.ImportAsset(assetPath, ImportAssetOptions.ForceUpdate);
    }
}
```

Additional resources: [AssetImporter.AddRemap](AssetImporter.AddRemap.md).
