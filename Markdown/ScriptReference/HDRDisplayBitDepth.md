---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDRDisplayBitDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDRDisplayBitDepth.html"
source_sha256: e546f25eea9307ab32edcf6255dc423c1817fec64834717a35baffc22c8e3c5f
---

# HDRDisplayBitDepth

enumeration

## Declaration

```csharp

```

### Description

Options for the number of bits for HDR output in each color channel of swap chain buffers. Applicable when an HDR display is active.

The bit count also defines the method Unity uses to render content to the display.

### Properties

| Property | Description |
| --- | --- |
| [BitDepth10](HDRDisplayBitDepth.BitDepth10.md) | Unity uses the R10G10B10A2 buffer format and Rec2020 primaries with ST2084 PQ encoding. |
| [BitDepth16](HDRDisplayBitDepth.BitDepth16.md) | Unity uses the R16G16B16A16 buffer format and Rec709 primaries with linear color (no encoding). |
