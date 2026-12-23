---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.EXRFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.EXRFlags.html"
source_sha256: 5cb2094a0bb884213b6914acc3a1741d48fe5be9ad8d814708d053d13d1468e4
---

# EXRFlags

enumeration

## Declaration

```csharp

```

### Description

Flags used to control the encoding to an EXR file.

Additional resources: [ImageConversion.EncodeToEXR](ImageConversion.EncodeToEXR.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Texture2D.EXRFlags.None.md) | No flag. This will result in an uncompressed 16-bit float EXR file. |
| [OutputAsFloat](Texture2D.EXRFlags.OutputAsFloat.md) | The texture will be exported as a 32-bit float EXR file (default is 16-bit). |
| [CompressZIP](Texture2D.EXRFlags.CompressZIP.md) | The texture will use the EXR ZIP compression format. |
| [CompressRLE](Texture2D.EXRFlags.CompressRLE.md) | The texture will use RLE (Run Length Encoding) EXR compression format (similar to Targa RLE compression). |
| [CompressPIZ](Texture2D.EXRFlags.CompressPIZ.md) | This texture will use Wavelet compression. This is best used for grainy images. |
