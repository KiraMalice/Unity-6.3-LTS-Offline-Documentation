---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidETC2FallbackOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidETC2FallbackOverride.html"
source_sha256: 252182fc60f725b766ef5d700142b9b1b8c90ef0ddfc3450842bf8bf3ecb7a22
---

# AndroidETC2FallbackOverride

enumeration

## Declaration

```csharp

```

### Description

This enumeration has values for different qualities to decompress an ETC2 texture on Android devices that don't support the ETC2 texture format.

### Properties

| Property | Description |
| --- | --- |
| [UseBuildSettings](AndroidETC2FallbackOverride.UseBuildSettings.md) | Use the value defined in Player build settings. |
| [Quality32Bit](AndroidETC2FallbackOverride.Quality32Bit.md) | Texture is decompressed to the TextureFormat.RGBA32 format. |
| [Quality16Bit](AndroidETC2FallbackOverride.Quality16Bit.md) | Texture is decompressed to a suitable 16-bit format. |
| [Quality32BitDownscaled](AndroidETC2FallbackOverride.Quality32BitDownscaled.md) | Texture is decompressed to the TextureFormat.RGBA32 format and downscaled to half of the original texture width and height. |
