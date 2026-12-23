---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateFragmentSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateFragmentSize.html"
source_sha256: 60e0479c6507983667f2f66bbece39f5876de5adb98b8d049643e34ec007dabe
---

# ShadingRateFragmentSize

enumeration

## Declaration

```csharp

```

### Description

Constants that specify the shading rate. Not all values are supported by all hardware. Avaibility should be queried first. See [ShadingRateInfo.availableFragmentSizes](Rendering.ShadingRateInfo-availableFragmentSizes.md) for details.  
  
Additional resources: [CommandBuffer.SetShadingRateFragmentSize](Rendering.CommandBuffer.SetShadingRateFragmentSize.md), [ShadingRateInfo.supportsPerImageTile](Rendering.ShadingRateInfo-supportsPerImageTile.md), [ShadingRateInfo.QueryNativeValue](Rendering.ShadingRateInfo.QueryNativeValue.md).

### Properties

| Property | Description |
| --- | --- |
| [FragmentSize1x1](Rendering.ShadingRateFragmentSize.FragmentSize1x1.md) | Specifies no change to the vertical and horizontal resolution. |
| [FragmentSize1x2](Rendering.ShadingRateFragmentSize.FragmentSize1x2.md) | Specifies that the shading rate should reduce vertical resolution 2x. |
| [FragmentSize2x1](Rendering.ShadingRateFragmentSize.FragmentSize2x1.md) | Specifies that the shading rate should reduce horizontal resolution 2x. |
| [FragmentSize2x2](Rendering.ShadingRateFragmentSize.FragmentSize2x2.md) | Specifies that the shading rate should reduce the resolution of both axes 2x. |
| [FragmentSize1x4](Rendering.ShadingRateFragmentSize.FragmentSize1x4.md) | Specifies that the shading rate should reduce vertical resolution 4x. |
| [FragmentSize4x1](Rendering.ShadingRateFragmentSize.FragmentSize4x1.md) | Specifies that the shading rate should reduce horizontal resolution 4x. |
| [FragmentSize2x4](Rendering.ShadingRateFragmentSize.FragmentSize2x4.md) | Specifies that the shading rate should reduce horizontal resolution 2x, and reduce vertical resolution 4x. |
| [FragmentSize4x2](Rendering.ShadingRateFragmentSize.FragmentSize4x2.md) | Specifies that the shading rate should reduce horizontal resolution 4x, and reduce vertical resolution 2x. |
| [FragmentSize4x4](Rendering.ShadingRateFragmentSize.FragmentSize4x4.md) | Specifies that the shading rate should reduce the resolution of both axes 4x. |
