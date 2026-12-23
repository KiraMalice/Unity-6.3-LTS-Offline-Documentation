---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-colorTemperature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-colorTemperature.html"
source_sha256: fd5505d4048a79f5920071faa2d6df722513b217e39bb47b9c24a07368528ce9
---

# [Light](Light.md).colorTemperature

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float colorTemperature;
```

### Description

The color temperature of the light.
Correlated Color Temperature (abbreviated as CCT) is multiplied with the color filter when calculating the final color of a light source. The color temperature of the electromagnetic radiation emitted from an ideal black body is defined as its surface temperature in Kelvin. White is 6500K according to the D65 standard. A candle light is 1800K and a soft warm light bulb is 2700K.
If you want to use colorTemperature, GraphicsSettings.lightsUseLinearIntensity and Light.useColorTemperature has to be enabled.
Additional resources: [GraphicsSettings.lightsUseLinearIntensity](Rendering.GraphicsSettings-lightsUseLinearIntensity.md), GraphicsSettings.useColorTemperature.
