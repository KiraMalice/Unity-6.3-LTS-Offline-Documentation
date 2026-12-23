---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-streamingMipmaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-streamingMipmaps.html"
source_sha256: a89dd6cf25dd5cc1280d4200ce8b69acc2ed6b8da439486de3d2e0d6c12538ce
---

# [TextureImporter](TextureImporter.md).streamingMipmaps

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool streamingMipmaps;
```

### Description

Enable mipmap streaming for this texture.

When mipmap streaming is enabled, Unity will automatically load only the mipmap levels needed to render the Scene based on the current camera positions.
Mipmap streaming must be enabled in order to use the Texture2D mipmap streaming API.  
  
Additional resources: [QualitySettings.streamingMipmapsActive](QualitySettings-streamingMipmapsActive.md).
