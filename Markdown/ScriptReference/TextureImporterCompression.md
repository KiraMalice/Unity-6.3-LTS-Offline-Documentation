---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterCompression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterCompression.html"
source_sha256: aec2bf15c2e980a08c7fb6ced61e5440c6b2036eb69f16931386149313a62957
---

# TextureImporterCompression

enumeration

## Declaration

```csharp

```

### Description

Select the kind of compression you want for your texture.

### Properties

| Property | Description |
| --- | --- |
| [Uncompressed](TextureImporterCompression.Uncompressed.md) | Texture will not be compressed. |
| [Compressed](TextureImporterCompression.Compressed.md) | Texture will be compressed using a standard format depending on the platform (DXT, ASTC, ...). |
| [CompressedHQ](TextureImporterCompression.CompressedHQ.md) | Texture will be compressed using a high quality format depending on the platform and availability (BC7, ASTC4x4, ...). |
| [CompressedLQ](TextureImporterCompression.CompressedLQ.md) | Texture will be compressed using a low quality but high performance, high compression format depending on the platform and availability (2bpp PVRTC, ASTC8x8, ...). |
