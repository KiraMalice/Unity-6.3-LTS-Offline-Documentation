---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-irradianceBudget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-irradianceBudget.html"
source_sha256: c69c9a8c56e99f528175c261611f2d00746bfde145694c9f63b701a074b499bc
---

# [LightmapParameters](LightmapParameters.md).irradianceBudget

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public int irradianceBudget;
```

### Description

The amount of data used for Enlighten Realtime Global Illumination texels. Specifies how detailed view of the Scene a texel has. Small values mean more averaged out lighting.

**Performance impact:** It affects the memory footprint and the rate of lighting updates.
