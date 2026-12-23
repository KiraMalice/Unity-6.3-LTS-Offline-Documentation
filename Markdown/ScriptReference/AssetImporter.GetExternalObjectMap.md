---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.GetExternalObjectMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.GetExternalObjectMap.html"
source_sha256: 56b6fd7cd993544962b6dc0a3af28402b344302cbb8f87997b2c5560eef35d20
---

# [AssetImporter](AssetImporter.md).GetExternalObjectMap

## Declaration

```csharp
public Dictionary<SourceAssetIdentifier,Object> GetExternalObjectMap();
```

### Returns

**Dictionary<SourceAssetIdentifier,Object>**
The map between a sub-asset and an external Asset.

### Description

Gets a copy of the external object map used by the AssetImporter.

Changing the map does not affect the state of the AssetImporter.  
  
Additional resources: [AssetImporter.AddRemap](AssetImporter.AddRemap.md), [AssetImporter.RemoveRemap](AssetImporter.RemoveRemap.md).

```csharp
using UnityEditor;
using UnityEngine;

public class GetExternalObjectMapExample
{
    [MenuItem("Tools/GetExternalObjectMapExample")]
    static void Example()
    {
        var importer = AssetImporter.GetAtPath("Path/To/Your/Asset");
        //Get external object map from asset pack importer
        var externalObjectMap = importer.GetExternalObjectMap();
        
        //Log each external reference if any exist; otherwise, report that none are present
        if (externalObjectMap.Count > 0)
        {
            foreach (var map in externalObjectMap)
            {
                Debug.Log($"{map.Value} path: {map.Key} in asset pack importer at path: {importer.assetPath}");
            }
        }
        else
        {
            Debug.Log("No external object map found for the specified asset pack importer.");
        }
    }
}
```
