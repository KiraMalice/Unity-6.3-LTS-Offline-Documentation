---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BlendOp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BlendOp.html"
source_sha256: 6eb80c223f977f5908fc0a38133aa0353ad3fcd8b2a30b1dc80fa2c6ee55f930
---

# BlendOp

enumeration

## Declaration

```csharp

```

### Description

Blend operation.

The blend operation that is used to combine the pixel shader output with the render target. This can be passed through Material.SetInt() to change the blend operation during runtime.  
  
Note that the logical operations are only supported in Gamma (non-sRGB) colorspace, on DX11.1 hardware running on DirectX 11.1 runtime.  
  
Advanced OpenGL blend operations are supported only on hardware supporting either GL\_KHR\_blend\_equation\_advanced or GL\_NV\_blend\_equation\_advanced and may require use of [GL.RenderTargetBarrier](GL.RenderTargetBarrier.md). In addition, the shaders that are used with the advanced blend operations must have a UNITY\_REQUIRE\_ADVANDED\_BLEND(mode) declaration in the shader code where mode is one of the blend operations or "all\_equations" for supporting all advanced blend operations (see the KHR\_blend\_equation\_advanced spec for other values).

### Properties

| Property | Description |
| --- | --- |
| [Add](Rendering.BlendOp.Add.md) | Add (s + d). |
| [Subtract](Rendering.BlendOp.Subtract.md) | Subtract. |
| [ReverseSubtract](Rendering.BlendOp.ReverseSubtract.md) | Reverse subtract. |
| [Min](Rendering.BlendOp.Min.md) | Min. |
| [Max](Rendering.BlendOp.Max.md) | Max. |
| [LogicalClear](Rendering.BlendOp.LogicalClear.md) | Logical Clear (0). |
| [LogicalSet](Rendering.BlendOp.LogicalSet.md) | Logical SET (1) (D3D11.1 only). |
| [LogicalCopy](Rendering.BlendOp.LogicalCopy.md) | Logical Copy (s) (D3D11.1 only). |
| [LogicalCopyInverted](Rendering.BlendOp.LogicalCopyInverted.md) | Logical inverted Copy (!s) (D3D11.1 only). |
| [LogicalNoop](Rendering.BlendOp.LogicalNoop.md) | Logical No-op (d) (D3D11.1 only). |
| [LogicalInvert](Rendering.BlendOp.LogicalInvert.md) | Logical Inverse (!d) (D3D11.1 only). |
| [LogicalAnd](Rendering.BlendOp.LogicalAnd.md) | Logical AND (s & d) (D3D11.1 only). |
| [LogicalNand](Rendering.BlendOp.LogicalNand.md) | Logical NAND !(s & d). D3D11.1 only. |
| [LogicalOr](Rendering.BlendOp.LogicalOr.md) | Logical OR (s | d) (D3D11.1 only). |
| [LogicalNor](Rendering.BlendOp.LogicalNor.md) | Logical NOR !(s | d) (D3D11.1 only). |
| [LogicalXor](Rendering.BlendOp.LogicalXor.md) | Logical XOR (s XOR d) (D3D11.1 only). |
| [LogicalEquivalence](Rendering.BlendOp.LogicalEquivalence.md) | Logical Equivalence !(s XOR d) (D3D11.1 only). |
| [LogicalAndReverse](Rendering.BlendOp.LogicalAndReverse.md) | Logical reverse AND (s & !d) (D3D11.1 only). |
| [LogicalAndInverted](Rendering.BlendOp.LogicalAndInverted.md) | Logical inverted AND (!s & d) (D3D11.1 only). |
| [LogicalOrReverse](Rendering.BlendOp.LogicalOrReverse.md) | Logical reverse OR (s | !d) (D3D11.1 only). |
| [LogicalOrInverted](Rendering.BlendOp.LogicalOrInverted.md) | Logical inverted OR (!s | d) (D3D11.1 only). |
| [Multiply](Rendering.BlendOp.Multiply.md) | Multiply (Advanced OpenGL blending). |
| [Screen](Rendering.BlendOp.Screen.md) | Screen (Advanced OpenGL blending). |
| [Overlay](Rendering.BlendOp.Overlay.md) | Overlay (Advanced OpenGL blending). |
| [Darken](Rendering.BlendOp.Darken.md) | Darken (Advanced OpenGL blending). |
| [Lighten](Rendering.BlendOp.Lighten.md) | Lighten (Advanced OpenGL blending). |
| [ColorDodge](Rendering.BlendOp.ColorDodge.md) | Color dodge (Advanced OpenGL blending). |
| [ColorBurn](Rendering.BlendOp.ColorBurn.md) | Color burn (Advanced OpenGL blending). |
| [HardLight](Rendering.BlendOp.HardLight.md) | Hard light (Advanced OpenGL blending). |
| [SoftLight](Rendering.BlendOp.SoftLight.md) | Soft light (Advanced OpenGL blending). |
| [Difference](Rendering.BlendOp.Difference.md) | Difference (Advanced OpenGL blending). |
| [Exclusion](Rendering.BlendOp.Exclusion.md) | Exclusion (Advanced OpenGL blending). |
| [HSLHue](Rendering.BlendOp.HSLHue.md) | HSL Hue (Advanced OpenGL blending). |
| [HSLSaturation](Rendering.BlendOp.HSLSaturation.md) | HSL saturation (Advanced OpenGL blending). |
| [HSLColor](Rendering.BlendOp.HSLColor.md) | HSL color (Advanced OpenGL blending). |
| [HSLLuminosity](Rendering.BlendOp.HSLLuminosity.md) | HSL luminosity (Advanced OpenGL blending). |
