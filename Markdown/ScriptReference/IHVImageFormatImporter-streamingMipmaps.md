---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IHVImageFormatImporter-streamingMipmaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IHVImageFormatImporter-streamingMipmaps.html"
source_sha256: ae8d1e6bb0157c5f6534c9412f8fad9deac1fa24c121154932eb58d87ff5bbf6
---

# [IHVImageFormatImporter](IHVImageFormatImporter.md).streamingMipmaps

## Declaration

```csharp
public bool streamingMipmaps;
```

### Description

Enable mipmap streaming for this texture.

When mipmap streaming is enabled, Unity will automatically load only the mipmap levels needed to render the Scene based on the current camera positions.
Mipmap streaming must be enabled in order to use the Texture2D mipmap streaming API.  
  
Additional resources: [QualitySettings.streamingMipmapsActive](QualitySettings-streamingMipmapsActive.md).
