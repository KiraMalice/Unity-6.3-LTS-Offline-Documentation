---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransferFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransferFunction.html"
source_sha256: 4054f2cea9103a70e63802b73ffe6499bddedfe95ec0d985f9fee92b6ed2c40b
---

# TransferFunction

enumeration

## Declaration

```csharp

```

### Description

Contains electro-optical transfer function (EOTF) options, which describe how the final rendered video signal is converted to physical light intensity on display devices.

Selecting the appropriate transfer function ensures that the color representation is accurate and consistent across different display systems.  
Unity selects the appropriate transfer function based on the selected [ColorGamut](ColorGamut.md).

### Properties

| Property | Description |
| --- | --- |
| [sRGB](TransferFunction-sRGB.md) | sRGB transfer function, commonly used for Standard Dynamic Range (SDR) displays. |
| [BT1886](TransferFunction.BT1886.md) | ITU-R BT.1886 transfer function, standard for HDTV. |
| [PQ](TransferFunction.PQ.md) | Perceptual Quantizer (PQ), also known as SMPTE ST 2084 transfer function, used for High Dynamic Range (HDR) displays. |
| [Linear](TransferFunction.Linear.md) | Linear transfer function, where output luminance is directly proportional to input. |
| [Gamma22](TransferFunction.Gamma22.md) | Gamma 2.2 transfer function, common in CRT displays. |
