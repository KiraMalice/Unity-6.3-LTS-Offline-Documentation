---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-lightsUseLinearIntensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-lightsUseLinearIntensity.html"
source_sha256: d8df6a0e9c784bc23e0150d15b61fd62b5b50a689c0828e6e38a5fbefdc6d7e7
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).lightsUseLinearIntensity

## Declaration

```csharp
public static bool lightsUseLinearIntensity;
```

### Description

If this is true, Light intensity is multiplied against linear color values. If it is false, gamma color values are used.

Light intensity is multiplied by the linear color value when lightsUseLinearIntensity
is enabled. This is physically correct but not the default for 3D projects created with
Unity 5.6 and newer. By default [lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md) is set to false.  
  
2D projects will have [lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md) set to disabled by default.
When disabled, the gamma color value is multiplied with the intensity.
If you want to use [lightsUseColorTemperature](Rendering.GraphicsSettings-lightsUseColorTemperature.md), [lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md) has to be
enabled.  
  
If you enable [lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md) on an existing project, all your Lights will
need to be tweaked to regain their original look.  
  
Additional resources: [GraphicsSettings.lightsUseColorTemperature](Rendering.GraphicsSettings-lightsUseColorTemperature.md), [Light.colorTemperature](Light-colorTemperature.md).
