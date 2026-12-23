---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapSettings-lightProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapSettings-lightProbes.html"
source_sha256: e6c750b090ad96fcbb0a5fb19dd64410f5169db780e2268c7d6b9dabbb79b28f
---

# [LightmapSettings](LightmapSettings.md).lightProbes

## Declaration

```csharp
public static LightProbes lightProbes;
```

### Description

Baked Light Probe data.

The data includes: probe positions, Spherical Harmonics (SH) coefficients and the tetrahedral tessellation. The data is a merged representation of the light probe data from all loaded scenes. For more information, see [LightProbes](LightProbes.md).  
  
Use this property to swap between pre-baked [LightProbes](LightProbes.md) objects at runtime.  
  
Additional resources: [Light Probes in the Unity Manual](../Manual/LightProbes.md).
