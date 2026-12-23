---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetShadingRateFragmentSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetShadingRateFragmentSize.html"
source_sha256: 6b2b15a210465fc45a9cd0a89eed3b55588c1b47db3a5c7c37b19898385c21e0
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetShadingRateFragmentSize

## Declaration

```csharp
public void SetShadingRateFragmentSize(Rendering.ShadingRateFragmentSize shadingRateFragmentSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shadingRateFragmentSize | Shading rate to set as the base rate. |

### Description

Add a "set base shading rate" command.

In a draw call, the final shading rate is influenced by three key components: the base shading rate, shading rate combiners, and the shading rate image.
The base shading rate serves as the default when no other specifications are provided.
The shading rate combiners dictate the manner in which the base shading rate interacts with the shading rate image.
If not explicitly specified, the default [ShadingRateFragmentSize.FragmentSize1x1](Rendering.ShadingRateFragmentSize.FragmentSize1x1.md) is employed.
It's essential to note that Unity currently does not offer complete support for variable rate shading, and the associated method is reserved for future use.  
  
Additional resources: [SystemInfo.supportsVariableRateShading](SystemInfo-supportsVariableRateShading.md).
