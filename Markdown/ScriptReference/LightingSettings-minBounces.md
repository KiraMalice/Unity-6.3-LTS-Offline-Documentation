---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-minBounces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-minBounces.html"
source_sha256: f04161732aa784debf748bed31dc6ba2a5315675beed8a23dfc95eec346f4391
---

# [LightingSettings](LightingSettings.md).minBounces

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public int minBounces;
```

### Description

Stores the minimum number of bounces the Progressive Lightmapper computes for indirect lighting. (Editor only)

To reduce the computational load and improve performance during bakes, the Progressive Lightmapper terminates light paths that contribute little to the appearance of the Scene lighting. Light paths are weighted so that those with low intensity are more likely to be terminated first. This technique is known as Russian Roulette.  
  
`minBounces` determines the minimum number of bounces for an indirect light path before Unity applies the Russian Roulette technique.  
  
Default value: 2. Range: 0–100. Lower values reduce bake times, but increase lightmap noise. Higher values increase bake times, but reduce lightmap noise.  
  
To disable the Russian Roulette technique, set `minBounces` to the same value as LightmapSettings.maxBounces.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Min Bounces** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), LightmapSettings.maxBounces.
