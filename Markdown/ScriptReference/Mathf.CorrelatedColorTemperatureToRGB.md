---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.CorrelatedColorTemperatureToRGB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.CorrelatedColorTemperatureToRGB.html"
source_sha256: 4c25842767701f8eb907d4f56ca65832da92c5e3eb2b12b7c1b12b3165afc522
---

# [Mathf](Mathf.md).CorrelatedColorTemperatureToRGB

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static Color CorrelatedColorTemperatureToRGB(float kelvin);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kelvin | Temperature in Kelvin. Range 1000 to 40000 Kelvin. |

### Returns

**Color**
Correlated Color Temperature as floating point RGB color.

### Description

Convert a color temperature in Kelvin to RGB color.

Given a correlated color temperature (in Kelvin), estimate the RGB equivalent. Curve fit error is max 0.008.  
  
Correlated color temperature is defined as the color temperature of the electromagnetic radiation emitted from an ideal black body with its surface temperature given in degrees Kelvin.  
  
Temperature must fall between 1000 and 40000 degrees.
