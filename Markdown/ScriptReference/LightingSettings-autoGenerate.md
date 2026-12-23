---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-autoGenerate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-autoGenerate.html"
source_sha256: b3dd8bcac566907ad813c5c06f5c29abea967397093f07cafcf347ba8eefe1b4
---

**Method group is Obsolete**

# [LightingSettings](LightingSettings.md).autoGenerate

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool autoGenerate;
```

### Description

Deprecated as Auto Generate lighting is no longer supported. Whether the Unity Editor automatically precomputes lighting data when the Scene data changes. (Editor only).

When this is set to `true`, the Editor automatically bakes lightmaps, Light Probes and Reflection Probes when you make changes to your Scene. When this is set to `false`, Unity does not automatically bake this data. The default value is `false`.  
  
When this is set to `false`, you can instruct Unity to perform the bake by pressing the **Generate Lighting** button in the [Lighting window](../Manual/lighting-window.md), or by using the [Lightmapping.Bake](Lightmapping.Bake.md) or [Lightmapping.BakeAsync](Lightmapping.BakeAsync.md) APIs.  
  
This setting applies to the Baked Global Illumination system and the Enlighten Realtime Global Illumination system.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Auto Generate** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), [Lighting window](../Manual/lighting-window.md), [Lightmapping.Bake](Lightmapping.Bake.md), [Lightmapping.BakeAsync](Lightmapping.BakeAsync.md).
