---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidAssetPackImporter.GetAllImporters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidAssetPackImporter.GetAllImporters.html"
source_sha256: a1b7b19b74ae069d8e93657552f906d67dac89de1bd5115f175df86cc93606dd
---

# [AndroidAssetPackImporter](AndroidAssetPackImporter.md).GetAllImporters

## Declaration

```csharp
public static AndroidAssetPackImporter[] GetAllImporters();
```

### Returns

**AndroidAssetPackImporter[]**
Returns an array with all Android asset pack importers.

### Description

Gets all Android asset pack importers.

```csharp
using UnityEditor;
using UnityEngine;

public class GetAllImportersExample
{
    [MenuItem("Tools/GetAllImportersExample")]
    static void Example()
    {
        //Get all asset pack importers 
        var importers = AndroidAssetPackImporter.GetAllImporters();
        
        foreach (var importer in importers)
        {
            Debug.Log($"Asset pack importer found at: {importer.assetPath}");
        }
    }
}
```
