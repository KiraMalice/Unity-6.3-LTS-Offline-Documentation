---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-lightProbeSampleCountMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-lightProbeSampleCountMultiplier.html"
source_sha256: c305f2cadea8747f7885c8b80bfa868ed5e77a4ab6ba470fcd8ff60aa093af67
---

# [LightingSettings](LightingSettings.md).lightProbeSampleCountMultiplier

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public float lightProbeSampleCountMultiplier;
```

### Description

Specifies the number of samples to use for Light Probes relative to the number of samples for lightmap texels. (Editor only).

The default value is 4.  
  
This value is a multiplier of [directSampleCount](LightingSettings-directSampleCount.md), [indirectSampleCount](LightingSettings-indirectSampleCount.md) and [environmentSampleCount](LightingSettings-environmentSampleCount.md). This multiplier is used to account for the fact that Light Probes have to sample a larger area and therefore require more samples than a lightmap texel. If you increase this value, the quality of your Light Probes might improve, but baking takes more time. This can help in cases where Light Probes appear inconsistent with other baked lighting in the Scene.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Light Probe Sample Multiplier** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md).
