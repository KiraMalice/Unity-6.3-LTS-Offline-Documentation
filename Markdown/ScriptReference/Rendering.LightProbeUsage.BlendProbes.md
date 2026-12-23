---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightProbeUsage.BlendProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightProbeUsage.BlendProbes.html"
source_sha256: 1d2fa7c7d9d8c95e88b73889ad7be2f717c88171c3bf9a44b6c1e41074d511c7
---

# [LightProbeUsage](Rendering.LightProbeUsage.md).BlendProbes

## Declaration

```csharp

```

### Description

Simple light probe interpolation is used.

If baked light probes are present in the Scene, an interpolated light probe will be calculated for this object and set as built-in shader uniform variables. Surface shaders use this information automatically. To add light probe contribution to your custom non-surface shaders, use ShadeSH9(worldSpaceNormal) in your vertex or pixel shader.  
  
Additional resources: [Light Probes](../Manual/LightProbes.md).
