---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.CopySHCoefficientArraysFrom.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.CopySHCoefficientArraysFrom.html"
source_sha256: b78e0034aa381ca5e4375abfa62c1b0d6ba5381a994d161e1015c263888e14d0
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).CopySHCoefficientArraysFrom

## Declaration

```csharp
public void CopySHCoefficientArraysFrom(List<SphericalHarmonicsL2> lightProbes);
```

## Declaration

```csharp
public void CopySHCoefficientArraysFrom(SphericalHarmonicsL2[] lightProbes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lightProbes | The array of SH values to copy from. |

### Description

This function converts and copies the entire source array into 7 Vector4 property arrays named `unity_SHAr`, `unity_SHAg`, `unity_SHAb`, `unity_SHBr`, `unity_SHBg`, `unity_SHBb` and `unity_SHC` for use with instanced [light probe](../Manual/LightProbes.md) rendering.

If the array properties don't exist on the MaterialPropertyBlock, they will be created with the length of the source array.  
Call [LightProbes.CalculateInterpolatedLightAndOcclusionProbes](LightProbes.CalculateInterpolatedLightAndOcclusionProbes.md) to calculate SH values at the given world space positions.  
ArgumentNullException is thrown if `lightProbes` is `null`.  
Note that all MaterialPropertyBlock arrays can only have a maximum of 1023 elements. Warnings are printed and the excess array elements are ignored if the source array exceeds the range.  
  
Additional resources: [CopyProbeOcclusionArrayFrom](MaterialPropertyBlock.CopyProbeOcclusionArrayFrom.md), [Graphics.RenderMeshInstanced](Graphics.RenderMeshInstanced.md), [CommandBuffer.DrawMeshInstanced](Rendering.CommandBuffer.DrawMeshInstanced.md).

---

## Declaration

```csharp
public void CopySHCoefficientArraysFrom(SphericalHarmonicsL2[] lightProbes,
int sourceStart,
int destStart,
int count);
```

## Declaration

```csharp
public void CopySHCoefficientArraysFrom(List<SphericalHarmonicsL2> lightProbes,
int sourceStart,
int destStart,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lightProbes | The array of SH values to copy from. |
| sourceStart | The index of the first element in the source array to copy from. |
| destStart | The index of the first element in the destination MaterialPropertyBlock array to copy to. |
| count | The number of elements to copy. |

### Description

This function converts and copies the source array into 7 Vector4 property arrays named `unity_SHAr`, `unity_SHAg`, `unity_SHAb`, `unity_SHBr`, `unity_SHBg`, `unity_SHBb` and `unity_SHC` with the specified source and destination range for use with instanced [light probe](../Manual/LightProbes.md) rendering.

If the array properties don't exist on the MaterialPropertyBlock, they will be created with the length of the spcified range.  
Call [LightProbes.CalculateInterpolatedLightAndOcclusionProbes](LightProbes.CalculateInterpolatedLightAndOcclusionProbes.md) to calculate SH values at the given world space positions.  
ArgumentNullException is thrown if `occlusionProbes` is `null`.  
ArgumentOutOfRangeException is thrown if the source or destination range is invalid.  
Note that all MaterialPropertyBlock arrays can only have a maximum of 1023 elements. Warnings are printed and the excess array elements are ignored if the source array exceeds the range.  
  
Additional resources: [CopyProbeOcclusionArrayFrom](MaterialPropertyBlock.CopyProbeOcclusionArrayFrom.md), [Graphics.RenderMeshInstanced](Graphics.RenderMeshInstanced.md), [CommandBuffer.DrawMeshInstanced](Rendering.CommandBuffer.DrawMeshInstanced.md).
