---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransferFunction.PQ.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransferFunction.PQ.html"
source_sha256: 7b583282e3b1b9802f8d2f76b35604dc37a6ceab0776ecb38fb2a1742ddcb8f0
---

# [TransferFunction](TransferFunction.md).PQ

## Declaration

```csharp

```

### Description

Perceptual Quantizer (PQ), also known as SMPTE ST 2084 transfer function, used for High Dynamic Range (HDR) displays.

The Perceptual Quantizer (PQ) transfer function is a newer version of a traditional gamma curve used in Standard Dynamic Range (SDR) displays.  
Unlike the gamma curve, which is a simple power-law function, the PQ curve is designed to better align with the non-linear way the human eye perceives luminance.  
The function is designed for High Dynamic Range (HDR) displays, enabling a more accurate and perceptually uniform representation of brightness across a wide range of luminance levels, up to 10,000 nits.  
  
For more information, refer to [SMPTE reference document for ST 2084](https://pub.smpte.org/latest/st2084/st2084-2014.pdf) and [Dolby's Reference Level Guidelines For PQ (BT.2100)](https://professional.dolby.com/siteassets/pdfs/operational-guidelines-for-pq.pdf).  
  
Unity uses this EOTF when the [ColorGamut](ColorGamut.md) of the display is [ColorGamut.HDR10](ColorGamut.HDR10.md) or [ColorGamut.DolbyHDR](ColorGamut.DolbyHDR.md).
