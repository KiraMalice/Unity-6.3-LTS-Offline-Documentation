---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter-importSettingsMissing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter-importSettingsMissing.html"
source_sha256: 5e457b6f31c3207b6a906d293455a0dc9c987c9b704dbfa35c6364fadd18e0ac
---

# [AssetImporter](AssetImporter.md).importSettingsMissing

## Declaration

```csharp
public bool importSettingsMissing;
```

### Description

The value is true when no meta file is provided with the imported asset.

```csharp
using UnityEngine;
using UnityEditor;

public class ImportSettingsMissingExample : MonoBehaviour
{
    [MenuItem("Tools/ImportSettingsMissingExample")]
    static void Example()
    {
        var importers = AndroidAssetPackImporter.GetAllImporters();
        
        foreach (var importer in importers)
        {
            //Get the importSettingsMissing property
            var isMissing = importer.importSettingsMissing;
            var path = importer.assetPath;
            
            //Check if import settings are missing and re-import the asset if needed
            if (isMissing)
            {
                AssetDatabase.ImportAsset(path, ImportAssetOptions.ForceUpdate);
                Debug.Log($"Import settings were missing for: {path}. Asset re-imported.");
            }
            else
            {
                Debug.Log($"Import settings are present for: {path}");
            }
        }
    }
}
```
