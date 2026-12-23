---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-lightsUseColorTemperature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-lightsUseColorTemperature.html"
source_sha256: cef4db95f62d0d1714f0216961ecabca8265beba2b7403190218942a123ee5f9
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).lightsUseColorTemperature

## Declaration

```csharp
public static bool lightsUseColorTemperature;
```

### Description

Whether to use a Light's color temperature when calculating the final color of that Light."

Enable to use the correlated color temperature (abbreviated as CCT) for adjusting light color. CCT is a natural way to set light color based on the physical properties of the light source. The CCT is multiplied with the color filter when calculating the final color of a light source. The color temperature of the electromagnetic radiation emitted from an ideal black body is defined as its surface temperature in degrees Kelvin. White is 6500K according to the D65 standard. A candle light is 1800K and a soft warm light bulb is 2700K.
If you want to use lightsUseColorTemperature, lightsUseLinearIntensity has to be enabled to ensure physically correct output.  
  
Additional resources: [GraphicsSettings.lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md), [[Light.useColorTemperature], [Light.colorTemperature](Light-colorTemperature.md).
