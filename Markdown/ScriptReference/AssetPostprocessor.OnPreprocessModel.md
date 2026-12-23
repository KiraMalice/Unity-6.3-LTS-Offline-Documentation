---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPreprocessModel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPreprocessModel.html"
source_sha256: 07574d007c550f6633e2e127a61855d6073e08412aa58b8abf542d19a83e35b7
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPreprocessModel()

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification just before a model (.fbx, .mb file etc.) is imported.

This lets you control the import settings through code.

```csharp
using UnityEngine;
using UnityEditor;

// Disable import of materials if the file contains
// the @ sign marking it as an animation.
public class Example : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPreprocessModel()
    {
        if (assetPath.Contains("@"))
        {
            ModelImporter modelImporter = assetImporter as ModelImporter;
            modelImporter.materialImportMode = ModelImporterMaterialImportMode.None;
        }
    }
}
```
