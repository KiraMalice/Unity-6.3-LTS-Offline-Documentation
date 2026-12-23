---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetShadingRateCombiner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetShadingRateCombiner.html"
source_sha256: d5e7dcb51b45ca23d5799d00eb0f7a993bea96a04c1a77fb054181faab66566f
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetShadingRateCombiner

## Declaration

```csharp
public void SetShadingRateCombiner(Rendering.ShadingRateCombinerStage stage,
Rendering.ShadingRateCombiner combiner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stage | Stage at which the shading rate combiner will be set. |
| combiner | Shading rate combiner to set. |

### Description

Sets the shading rate combiner for a specific stage.

In a draw call, the final shading rate is influenced by three key components: the base shading rate, shading rate combiners, and the shading rate image.
The base shading rate serves as the default when no other specifications are provided.
The shading rate combiners dictate the manner in which the base shading rate interacts with the shading rate image.
If not explicitly specified, the default [ [ShadingRateCombiner.Keep](Rendering.ShadingRateCombiner.Keep.md), [ShadingRateCombiner.Keep](Rendering.ShadingRateCombiner.Keep.md) ] is employed.
It's essential to note that Unity currently does not offer complete support for variable rate shading, and the associated method is reserved for future use.  
  
Additional resources: [SystemInfo.supportsVariableRateShading](SystemInfo-supportsVariableRateShading.md), [ShadingRateCombinerStage](Rendering.ShadingRateCombinerStage.md).
