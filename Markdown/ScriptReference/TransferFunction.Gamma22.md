---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransferFunction.Gamma22.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransferFunction.Gamma22.html"
source_sha256: c623c80c583b3482e3ad6fe06b2d9700df85a96a90868ba3299c0b86ec256aa7
---

# [TransferFunction](TransferFunction.md).Gamma22

## Declaration

```csharp

```

### Description

Gamma 2.2 transfer function, common in CRT displays.

The Gamma 2.2 transfer function applies a simple power-law relationship between the input signal and the output luminance.  
Both its inputs and outputs are normalized to [0, 1], similar to [TransferFunction.BT1886](TransferFunction.BT1886.md) and [TransferFunction.Gamma22](TransferFunction.Gamma22.md) EOTFs.  
  
Unity uses this EOTF when the [ColorGamut](ColorGamut.md) of the display is [ColorGamut.P3D65G22](ColorGamut.P3D65G22.md).
