---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-streamingMipmaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-streamingMipmaps.html"
source_sha256: dda6b7dedb051661f24411cd29e479127e07ae00f4a5ab0bbfb876b912bc3346
---

# [TextureImporterSettings](TextureImporterSettings.md).streamingMipmaps

## Declaration

```csharp
public bool streamingMipmaps;
```

### Description

Enable mipmap streaming for this texture.

When mipmap streaming is enabled, Unity will automatically load only the mipmap levels needed to render the Scene based on the current camera positions.
Mipmap streaming must be enabled in order to use the Texture2D mipmap streaming API.
