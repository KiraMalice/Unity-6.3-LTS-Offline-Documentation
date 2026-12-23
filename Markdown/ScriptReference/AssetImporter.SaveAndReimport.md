---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.SaveAndReimport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.SaveAndReimport.html"
source_sha256: 2705990d86c9c01046994bab0cafc2d11cd31a3f7beb4447683dea3e4fd8064e
---

# [AssetImporter](AssetImporter.md).SaveAndReimport

## Declaration

```csharp
public void SaveAndReimport();
```

### Description

Save asset importer settings if asset importer is dirty.

Under the hood this calls [AssetDatabase.ImportAsset](AssetDatabase.ImportAsset.md).
Additional resources: [EditorUtility.SetDirty](EditorUtility.SetDirty.md).

```csharp
using UnityEngine;
using UnityEditor;
public class SaveAndReinportExample : MonoBehaviour
{
    [MenuItem("Tools/SaveAndReimportExample")]
    static void Example()
    {
        var importer = AssetImporter.GetAtPath("Path/To/Your/Asset");
        
        //Setting asset as dirty to mark it for reimport
        EditorUtility.SetDirty(importer);
        //Save and reimport to apply changes
        importer.SaveAndReimport();
    }
}
```
