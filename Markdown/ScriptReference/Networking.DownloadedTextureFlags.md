---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadedTextureFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadedTextureFlags.html"
source_sha256: a35664e08aed594bcdb3b996ee88d765009741ee7da99c30cd5d1ed83d391af8
---

# DownloadedTextureFlags

enumeration

## Declaration

```csharp

```

### Description

Flags to be set in [DownloadedTextureParams](Networking.DownloadedTextureParams.md) to indicate properties of the texture that will be created.

These flags should be combined using bitwise-or operator.

### Properties

| Property | Description |
| --- | --- |
| [None](Networking.DownloadedTextureFlags.None.md) | Special value indicating that none of the other options are being used. |
| [Readable](Networking.DownloadedTextureFlags.Readable.md) | Indicates that created texture must be readable. Allows reading values of texture pixels, but increases memory usage. |
| [MipmapChain](Networking.DownloadedTextureFlags.MipmapChain.md) | Indicates that created texture must have mipmaps (multiple versions of different quality of the same texture). More efficient, but uses more memory. |
| [LinearColorSpace](Networking.DownloadedTextureFlags.LinearColorSpace.md) | Indicates that a texture using linear color space must be created. |
