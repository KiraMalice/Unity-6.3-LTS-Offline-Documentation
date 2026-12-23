---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPreprocessTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPreprocessTexture.html"
source_sha256: d6225cc3ec21335c44e3a67495f4ccb849856acc8e6ab93654bb3171c114ad55
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPreprocessTexture()

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification just before the texture importer is run.

This lets you set up default values for the import settings.  
  
 Use this callback if you want to change the compression format of the texture.

```csharp
using UnityEngine;
using UnityEditor;

// Automatically convert any texture file with "_bumpmap"
// in its file name into a normal map.

class MyTexturePostprocessor : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPreprocessTexture()
    {
        if (assetPath.Contains("_bumpmap"))
        {
            TextureImporter textureImporter  = (TextureImporter)assetImporter;
            textureImporter.convertToNormalmap = true;
        }
    }
}
```
