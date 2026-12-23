---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetShadingRateImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetShadingRateImage.html"
source_sha256: fda57c247ab06785886ed9f5c2324e97ecda30cfd46f9548d1d411bbded040ef
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetShadingRateImage

## Declaration

```csharp
public void SetShadingRateImage(ref Rendering.RenderTargetIdentifier shadingRateImage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shadingRateImage | The shading rate image to use with variable rate shading. |

### Description

Add a "set shading rate image" command.

In a draw call, the final shading rate is influenced by three key components: the base shading rate, shading rate combiners, and the shading rate image.
The base shading rate serves as the default when no other specifications are provided.
The shading rate combiners dictate the manner in which the base shading rate interacts with the shading rate image.
An invalid [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md) is the equivalent of [ShadingRateFragmentSize.FragmentSize1x1](Rendering.ShadingRateFragmentSize.FragmentSize1x1.md) for images.  
  
\*\*Note\*\*: To apply the shading rate value from the Shading Rate Image, set the [ShadingRateCombiner](Rendering.ShadingRateCombiner.md) for the fragment stage to `Override`, `Min`, or `Max`.  
  
Additional resources: [ShadingRateImage](Rendering.ShadingRateImage.md), [SystemInfo.supportsVariableRateShading](SystemInfo-supportsVariableRateShading.md), [CommandBuffer.SetShadingRateCombiner](Rendering.CommandBuffer.SetShadingRateCombiner.md).
