---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor-assetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor-assetPath.html"
source_sha256: 6743bc401dce96c026f2a803001116180a3847eaca5e66960b9aea1e014a1d6d
---

# [AssetPostprocessor](AssetPostprocessor.md).assetPath

## Declaration

```csharp
public string assetPath;
```

### Description

The path name of the asset being imported.

```csharp
using UnityEngine;
using UnityEditor;

// Automatically sets Textures settings upon first import and prints the
// path from  where is being imported

class CustomImportSettings : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPreprocessTexture()
    {
        Debug.Log("Importing texture to: " + assetPath);
        TextureImporter importer  = (TextureImporter)assetImporter;
        importer.textureFormat = TextureImporterFormat.ARGB32;
        importer.isReadable = true;
        importer.mipmapEnabled = false;
    }
}
```
