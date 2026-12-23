---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPostprocessMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPostprocessMaterial.html"
source_sha256: 3f04631347477cfd94dfb16d0003b7a25db15b7a5b6c5ec6472557c4bec530f9
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPostprocessMaterial(Material)

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification when a new Material is created during an import of a ModelImporter.

Use this method to modify the properties of newly created Material assets during import.  
  
Note: This method is only called by the ModelImporter when the ModelImporter.MaterialImportMode option is set to [ModelImporterMaterialImportMode.ImportStandard](ModelImporterMaterialImportMode.ImportStandard.md).

```csharp
using UnityEngine;
using UnityEditor;

public class MakeMaterialsRed : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPostprocessMaterial(Material material)
    {
        material.color = Color.red;
    }
}
```
