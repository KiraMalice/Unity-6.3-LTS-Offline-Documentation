---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightProbeUsage.CustomProvided.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightProbeUsage.CustomProvided.html"
source_sha256: 0f23df8c1971f3cb75f957383d36ae20e2968aaa2f7275da6c4934446040b090
---

# [LightProbeUsage](Rendering.LightProbeUsage.md).CustomProvided

## Declaration

```csharp

```

### Description

The light probe shader uniform values are extracted from the material property block set on the renderer.

Property `unity_SHAr`, `unity_SHAg`, `unity_SHAb`, `unity_SHBr`, `unity_SHBg`, `unity_SHBb` and `unity_SHC` will be set to zero if they are not part of the MaterialPropertyBlock.  
Property `unity_ProbesOcclusion` will be calculated as in normal lighting if it is not part of the MaterialPropertyBlock.  
  
Note that using the light probe values baked at a different place may lead to incorrect rendering, especially when local lights (i.e. point lights and spot lights) are used. This mode is more useful when drawing instanced objects with [Graphics.DrawMeshInstanced](Graphics.DrawMeshInstanced.md), where the light probe data is pre-calculated and provided as arrays.  
  
Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [MaterialPropertyBlock.CopySHCoefficientArraysFrom](MaterialPropertyBlock.CopySHCoefficientArraysFrom.md), [MaterialPropertyBlock.CopyProbeOcclusionArrayFrom](MaterialPropertyBlock.CopyProbeOcclusionArrayFrom.md).
