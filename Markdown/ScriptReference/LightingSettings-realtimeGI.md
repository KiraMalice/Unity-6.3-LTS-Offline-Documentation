---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-realtimeGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-realtimeGI.html"
source_sha256: 5d79d1ddd34feb82e257c48ecf1f0e25dbab1a4bb6f1f04d9dae1ce0c96157c8
---

# [LightingSettings](LightingSettings.md).realtimeGI

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool realtimeGI;
```

### Description

Whether to enable the Enlighten Realtime Global Illumination system for this Scene.

When this is set to `true`, this Scene uses the Enlighten Realtime Global Illumination system. When this is set to `false`, this Scene does not use the Enlighten Realtime Global Illumination system.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Realtime GI** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), [Realtime Global Illumination](../Manual/realtime-gi-using-enlighten.md).
