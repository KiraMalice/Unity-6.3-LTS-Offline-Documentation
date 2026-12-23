---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeProxyVolume.QualityMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeProxyVolume.QualityMode.html"
source_sha256: 0959614a6a4ac8fe8914731eac483615520f72db30997f250132285733facd45
---

# QualityMode

enumeration

[Switch to Manual](../Manual/class-LightProbeProxyVolume.md "Go to LightProbeProxyVolume Component in the Manual")

## Declaration

```csharp

```

### Description

An enum describing the Quality option used by the Light Probe Proxy Volume component.

Additional resources: [Light Probes](../Manual/LightProbes.md), [Light Probe Proxy Volume](LightProbeProxyVolume.md), [Spherical Harmonics(SH)](Rendering.SphericalHarmonicsL2.md).

### Properties

| Property | Description |
| --- | --- |
| [Low](LightProbeProxyVolume.QualityMode.Low.md) | This option will use only two SH coefficients bands: L0 and L1. The coefficients are sampled from the Light Probe Proxy Volume 3D Texture. Using this option might increase the draw call batch sizes by not having to change the L2 coefficients per Renderer. |
| [Normal](LightProbeProxyVolume.QualityMode.Normal.md) | This option will use L0 and L1 SH coefficients from the Light Probe Proxy Volume 3D Texture. The L2 coefficients are constant per Renderer. By having to provide the L2 coefficients, draw call batches might be broken. |
