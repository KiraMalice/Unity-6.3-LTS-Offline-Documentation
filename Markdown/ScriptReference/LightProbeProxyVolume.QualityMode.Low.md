---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeProxyVolume.QualityMode.Low.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeProxyVolume.QualityMode.Low.html"
source_sha256: 5049088728ca449584433e43bfd351b5647697e995d03228e2b61c7efe277f1e
---

# [LightProbeProxyVolume.QualityMode](LightProbeProxyVolume.QualityMode.md).Low

[Switch to Manual](../Manual/class-LightProbeProxyVolume.md "Go to LightProbeProxyVolume Component in the Manual")

## Declaration

```csharp

```

### Description

This option will use only two SH coefficients bands: L0 and L1. The coefficients are sampled from the Light Probe Proxy Volume 3D Texture. Using this option might increase the draw call batch sizes by not having to change the L2 coefficients per Renderer.

Additional resources: [Light Probes](../Manual/LightProbes.md), [Light Probe Proxy Volume](LightProbeProxyVolume.md), [Spherical Harmonics(SH)](Rendering.SphericalHarmonicsL2.md).
