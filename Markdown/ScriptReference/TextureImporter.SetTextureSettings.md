---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.SetTextureSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.SetTextureSettings.html"
source_sha256: 8fe5530505b7e82e6c5221b4ba1c01560ba58b50d049f188c7c22be16e1d9691
---

# [TextureImporter](TextureImporter.md).SetTextureSettings

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public void SetTextureSettings(TextureImporterSettings src);
```

### Description

Sets texture importers settings from [TextureImporterSettings](TextureImporterSettings.md) class.

```csharp
using UnityEngine;
using UnityEditor;

// Automatically convert any texture with "SingleChannel"
// in its path into a single channel texture, and set it to use the red color channel.

class SingleChannelPreprocessor : AssetPostprocessor
{
    void OnPreprocessTexture()
    {
        if (assetPath.Contains("SingleChannel"))
        {
            TextureImporter textureImporter  = (TextureImporter)assetImporter;
            textureImporter.textureType = TextureImporterType.SingleChannel;
            
            TextureImporterSettings settings = new TextureImporterSettings();
            textureImporter.ReadTextureSettings(settings);
            settings.singleChannelComponent = TextureImporterSingleChannelComponent.Red;
            textureImporter.SetTextureSettings(settings);
        }
    }
}
```

Additional resources: [TextureImporter.ReadTextureSettings](TextureImporter.ReadTextureSettings.md).
