---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTextureDescriptor-format.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTextureDescriptor-format.html"
source_sha256: f514bb9dae8fb12cc81b490598358f7fabcdf44f13af4c3c2e177a343deae46d
---

# [GraphicsTextureDescriptor](Rendering.GraphicsTextureDescriptor.md).format

## Declaration

```csharp
public Experimental.Rendering.GraphicsFormat format;
```

### Description

The pixel format for the `GraphicsTexture` expressed as a [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).

Not all graphics cards support all uses across formats.
Before enabling [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) on a GraphicsTexture, you can check if the `format` supports [GraphicsFormatUsage.Render](Experimental.Rendering.GraphicsFormatUsage.Render.md) usage by using [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md).
