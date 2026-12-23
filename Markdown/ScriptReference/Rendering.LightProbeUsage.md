---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightProbeUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightProbeUsage.html"
source_sha256: ae3c96b3d82830a0e788c6b8ae4b2ab0b3e315ea303b7df464806c5b0b409034
---

# LightProbeUsage

enumeration

## Declaration

```csharp

```

### Description

Light probe interpolation type.

Additional resources: [Light Probes](../Manual/LightProbes.md), [Light Probe Proxy Volume](LightProbeProxyVolume.md).

### Properties

| Property | Description |
| --- | --- |
| [Off](Rendering.LightProbeUsage.Off.md) | Light Probes are not used. The Scene's ambient probe is provided to the shader. |
| [BlendProbes](Rendering.LightProbeUsage.BlendProbes.md) | Simple light probe interpolation is used. |
| [UseProxyVolume](Rendering.LightProbeUsage.UseProxyVolume.md) | Uses a 3D grid of interpolated light probes. |
| [CustomProvided](Rendering.LightProbeUsage.CustomProvided.md) | The light probe shader uniform values are extracted from the material property block set on the renderer. |
