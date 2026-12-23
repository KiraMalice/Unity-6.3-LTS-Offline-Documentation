---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-directLightQuality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-directLightQuality.html"
source_sha256: b73851aef94eee0a06ed2c00a437dd6993b9ade183d74715546fe75c1016d8bf
---

# [LightmapParameters](LightmapParameters.md).directLightQuality

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public int directLightQuality;
```

### Description

The number of rays used for lights with an area. Allows for accurate soft shadowing.

This is the maximum number of rays to trace to any light with an area. Larger lights will require more rays to produce a noise-free output. The default value works with the majority of Scene setups, but you should increase this value if you observe noise. It can have a significant impact on performance, and for Scenes with lots of area lights, halving this value halves the baking time.
