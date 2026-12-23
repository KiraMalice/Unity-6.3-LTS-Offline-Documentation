---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor-assetImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor-assetImporter.html"
source_sha256: a17cdd2825cad2e1129ca0b7d1062e8face747a6c397e3b57738ea53961e4aa7
---

# [AssetPostprocessor](AssetPostprocessor.md).assetImporter

## Declaration

```csharp
public AssetImporter assetImporter;
```

### Description

Reference to the asset importer.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

// Set the scale of all the imported models to  "globalScaleModifier"
// and dont generate materials for the imported objects

public class CustomImportSettings : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    float globalScaleModifier  = 0.0028f;

    void OnPreprocessModel()
    {
        ModelImporter importer = (ModelImporter)assetImporter;
        importer.globalScale = globalScaleModifier;
        importer.materialImportMode = ModelImporterMaterialImportMode.None;
    }
}
```
