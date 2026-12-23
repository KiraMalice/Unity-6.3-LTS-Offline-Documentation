---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ResetShadingRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ResetShadingRate.html"
source_sha256: 84d345d71fd9a430c6b8e168637139e3b710835483e2d0708e003673745955f9
---

# [CommandBuffer](Rendering.CommandBuffer.md).ResetShadingRate

## Declaration

```csharp
public void ResetShadingRate();
```

### Description

Add a "reset all shading rate states and images to their defaults" command.

In a draw call, the final shading rate is influenced by three key components: the base shading rate, shading rate combiners, and the shading rate image.
The base shading rate serves as the default when no other specifications are provided.
The shading rate combiners dictate the manner in which the base shading rate interacts with the shading rate image.
The command resets the base shading rate to [ShadingRateFragmentSize.FragmentSize1x1](Rendering.ShadingRateFragmentSize.FragmentSize1x1.md), the combiners to [ [ShadingRateCombiner.Keep](Rendering.ShadingRateCombiner.Keep.md), [ShadingRateCombiner.Keep](Rendering.ShadingRateCombiner.Keep.md) ] and the shading rate image to `null`.
It's essential to note that Unity currently does not offer complete support for variable rate shading, and the associated method is reserved for future use.  
  
Additional resources: [CommandBuffer.SetShadingRateImage](Rendering.CommandBuffer.SetShadingRateImage.md), [SystemInfo.supportsVariableRateShading](SystemInfo-supportsVariableRateShading.md).
