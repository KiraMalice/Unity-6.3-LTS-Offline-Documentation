---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-modellingTolerance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-modellingTolerance.html"
source_sha256: 9e706a2345d7432432630f24cf27eaf2df094010c2fb5951765291f3851e0915
---

# [LightmapParameters](LightmapParameters.md).modellingTolerance

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public float modellingTolerance;
```

### Description

Maximum size of gaps that can be ignored for GI (multiplier on pixel size).

Can be used to alleviate issues when objects are close together and the gap between the objects should not be used in the calculation of GI. In some cases having an object near a surface may cause a dark halo on the surface around the perimeter of the object because there is a small gap between the object and the surface where nearly no light will enter causing a very dark pixel. These dark pixels can look bad if they are partially visible and not completely obscured by the object. Increasing the modelling tolerance will make the GI calculation ignore the parts of the pixel that are very near another surface. The value is multiplier on the pixel size. If you want to ignore 5mm gaps with a real-time resolution of 2 texels per meter you would need a modelling tolerance of 0.01.
