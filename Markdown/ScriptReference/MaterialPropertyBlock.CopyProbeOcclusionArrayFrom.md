---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.CopyProbeOcclusionArrayFrom.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.CopyProbeOcclusionArrayFrom.html"
source_sha256: d8a012211e90fda40480e27a1860aecda7103a4abb0b2ddb80edd0512d02a06a
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).CopyProbeOcclusionArrayFrom

## Declaration

```csharp
public void CopyProbeOcclusionArrayFrom(Vector4[] occlusionProbes);
```

## Declaration

```csharp
public void CopyProbeOcclusionArrayFrom(List<Vector4> occlusionProbes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| occlusionProbes | The array of probe occlusion values to copy from. |

### Description

This function copies the entire source array into a Vector4 property array named `unity_ProbesOcclusion` for use with instanced [Shadowmask](../Manual/LightMode-Mixed-Shadowmask.md) rendering.

If the array property doesn't exist on the MaterialPropertyBlock, it will be created with the length of the source array.  
Call [LightProbes.CalculateInterpolatedLightAndOcclusionProbes](LightProbes.CalculateInterpolatedLightAndOcclusionProbes.md) to calculate probe occlusion values at the given world space positions.  
ArgumentNullException is thrown if `occlusionProbes` is `null`.  
Note that all MaterialPropertyBlock arrays can only have a maximum of 1023 elements. Warnings are printed and the excess array elements are ignored if the source array exceeds the range.  
  
Additional resources: [CopySHCoefficientArraysFrom](MaterialPropertyBlock.CopySHCoefficientArraysFrom.md), [Graphics.RenderMeshInstanced](Graphics.RenderMeshInstanced.md), [CommandBuffer.DrawMeshInstanced](Rendering.CommandBuffer.DrawMeshInstanced.md).

---

## Declaration

```csharp
public void CopyProbeOcclusionArrayFrom(Vector4[] occlusionProbes,
int sourceStart,
int destStart,
int count);
```

## Declaration

```csharp
public void CopyProbeOcclusionArrayFrom(List<Vector4> occlusionProbes,
int sourceStart,
int destStart,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| occlusionProbes | The array of probe occlusion values to copy from. |
| sourceStart | The index of the first element in the source array to copy from. |
| destStart | The index of the first element in the destination MaterialPropertyBlock array to copy to. |
| count | The number of elements to copy. |

### Description

This function copies the source array into a Vector4 property array named `unity_ProbesOcclusion` with the specified source and destination range for use with instanced [Shadowmask](../Manual/LightMode-Mixed-Shadowmask.md) rendering.

If the array property doesn't exist on the MaterialPropertyBlock, it will be created with the length of the spcified range.  
Call [LightProbes.CalculateInterpolatedLightAndOcclusionProbes](LightProbes.CalculateInterpolatedLightAndOcclusionProbes.md) to calculate probe occlusion values at the given world space positions.  
ArgumentNullException is thrown if `occlusionProbes` is `null`.  
ArgumentOutOfRangeException is thrown if the source or destination range is invalid.  
Note that all MaterialPropertyBlock arrays can only have a maximum of 1023 elements. Warnings are printed and the excess array elements are ignored if the source array exceeds the range.  
  
Additional resources: [CopySHCoefficientArraysFrom](MaterialPropertyBlock.CopySHCoefficientArraysFrom.md), [Graphics.RenderMeshInstanced](Graphics.RenderMeshInstanced.md), [CommandBuffer.DrawMeshInstanced](Rendering.CommandBuffer.DrawMeshInstanced.md).
