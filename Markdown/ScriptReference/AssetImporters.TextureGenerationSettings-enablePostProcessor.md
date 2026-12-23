---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.TextureGenerationSettings-enablePostProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.TextureGenerationSettings-enablePostProcessor.html"
source_sha256: 1fd34b6bd0f634860e17b4ba2570335e02a628812f1bb8865cae18b07106fa25
---

# [TextureGenerationSettings](AssetImporters.TextureGenerationSettings.md).enablePostProcessor

## Declaration

```csharp
public bool enablePostProcessor;
```

### Description

When set to true, the [AssetPostprocessor](AssetPostprocessor.md) hooks will be called during texture generation. The following will hold for any AssetPostprocessors triggered through [TextureGenerator.GenerateTexture](AssetImporters.TextureGenerator.GenerateTexture.md)
- When the postprocessor is invoked [AssetPostprocessor.assetPath](AssetPostprocessor-assetPath.md) will be set to the assetPath value in this structure.
- The value of [AssetPostprocessor.context](AssetPostprocessor-context.md) will be set to null.
- Only OnPostprocessTexture, OnPostprocessCubemap, ... is called. The OnPreprocessTexture functions are not called.
