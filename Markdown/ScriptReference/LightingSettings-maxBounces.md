---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-maxBounces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-maxBounces.html"
source_sha256: 8b81854fd56a9175e7f6de11103fa5e7b39fe5086d91b906e9331edc327bd160
---

# [LightingSettings](LightingSettings.md).maxBounces

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public int maxBounces;
```

### Description

Stores the maximum number of bounces the Progressive Lightmapper computes for indirect lighting. (Editor only)

To reduce the computational load and improve performance during bakes, the Progressive Lightmapper terminates light paths that contribute little to the appearance of the Scene lighting. Light paths are weighted so that those with low intensity are more likely to be terminated first. This technique is known as Russian Roulette.  
  
`maxBounces` determines the maximum number of bounces for an indirect light path.  
  
Default value: 2. Range: 0–100. The higher the value, the longer the bake time. Values of up to 10 are suitable for most Scenes. Values higher than 10 might lead to significantly longer bake times.  
  
To disable the Russian Roulette technique, set `maxBounces` to the same value as LightmapSettings.minBounces.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Max Bounces** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), LightmapSettings.minBounces.
