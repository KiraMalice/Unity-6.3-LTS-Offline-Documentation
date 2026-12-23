---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPreprocessAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPreprocessAsset.html"
source_sha256: 1b9b152cad1e87786648b00730d7dabac42eb4bdfff498fb1377a29cace83353
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPreprocessAsset()

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification just before any Asset is imported.

This lets you control the import settings through code.

```csharp
using UnityEditor;

class MyModelPostprocessor : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPreprocessAsset()
    {
        if (assetImporter.importSettingsMissing)
        {
            ModelImporter modelImporter = assetImporter as ModelImporter;
            if (modelImporter != null)
            {
                if (!assetPath.Contains("@"))
                    modelImporter.importAnimation = false;
                modelImporter.materialImportMode = ModelImporterMaterialImportMode.None;
            }
        }
    }
}
```
