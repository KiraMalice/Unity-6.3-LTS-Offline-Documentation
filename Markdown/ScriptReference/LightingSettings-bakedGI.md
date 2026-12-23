---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-bakedGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-bakedGI.html"
source_sha256: 587b075436e92b9677b192737ce7d242d0709f9252a82aafc224776bdb488469
---

# [LightingSettings](LightingSettings.md).bakedGI

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool bakedGI;
```

### Description

Whether to enable the Baked Global Illumination system for this Scene.

When this is set to `true`, this Scene uses the Baked Global Illumination system. This means that you are able to generate baked lightmaps, Light Probes and Reflection Probes for this Scene.  
  
When this is set to `false`, this Scene does not use the Baked Global Illumination system. This means that you are unable to generate baked lightmaps and Light Probes for this Scene. At runtime, Unity will not load precomputed lighting data for this Scene, and Baked Lights and Mixed Lights will behave as real-time Lights.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Baked GI** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), [realtimeGI](LightingSettings-realtimeGI.md).
