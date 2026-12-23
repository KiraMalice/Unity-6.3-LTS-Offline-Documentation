---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransferFunction-sRGB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransferFunction-sRGB.html"
source_sha256: b5d3b0e9854e9252e0ca355a3c81b39f96bb3cfecff97b70b1eb2e5b6e6f1255
---

# [TransferFunction](TransferFunction.md).sRGB

## Declaration

```csharp

```

### Description

sRGB transfer function, commonly used for Standard Dynamic Range (SDR) displays.

The sRGB transfer function is a piece-wise function that includes a linear segment near zero to handle low-intensity values smoothly, and a power-law segment for the remaining parts of the curve, to align with human visual perception.  
Both its inputs and outputs are normalized to [0, 1], similar to [TransferFunction.BT1886](TransferFunction.BT1886.md) and [TransferFunction.Gamma22](TransferFunction.Gamma22.md) EOTFs.  
  
Unity uses this EOTF when the [ColorGamut](ColorGamut.md) of the display is [ColorGamut.sRGB](ColorGamut-sRGB.md) or [ColorGamut.DisplayP3](ColorGamut.DisplayP3.md).
