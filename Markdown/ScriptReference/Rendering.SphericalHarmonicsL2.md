---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SphericalHarmonicsL2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SphericalHarmonicsL2.html"
source_sha256: 73c23f3527e141875e2c4d84f8968446c5206f9be1e9bee0a69e288e51a37cdf
---

# SphericalHarmonicsL2

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Spherical harmonics up to the second order (3 bands, 9 coefficients).

Spherical harmonics (SH) represent a function or signal over directions, and are commonly used in computer graphics to efficiently evaluate smooth lighting. Unity uses them for [LightProbes](LightProbes.md) and environment lighting.  
  
L2 spherical harmonics is composed of 9 coefficients for each color channel.  
  
Additional resources: [RenderSettings.ambientMode](RenderSettings-ambientMode.md), [RenderSettings.ambientProbe](RenderSettings-ambientProbe.md), [LightProbes](LightProbes.md).

### Properties

| Property | Description |
| --- | --- |
| [this[int,int]](Rendering.SphericalHarmonicsL2.Index_operator.md) | Access individual SH coefficients. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddAmbientLight](Rendering.SphericalHarmonicsL2.AddAmbientLight.md) | Add an ambient light to the spherical harmonics. |
| [AddDirectionalLight](Rendering.SphericalHarmonicsL2.AddDirectionalLight.md) | Add a directional light to the spherical harmonics. |
| [Clear](Rendering.SphericalHarmonicsL2.Clear.md) | Clears the spherical harmonics coefficients to zero. |
| [Evaluate](Rendering.SphericalHarmonicsL2.Evaluate.md) | Evaluates the spherical harmonics for each given direction. The directions and results arrays must have the same size. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Rendering.SphericalHarmonicsL2-operator_ne.md) | Returns true if the spherical harmonics are different. |
| [operator \*](Rendering.SphericalHarmonicsL2-operator_multiply.md) | Scales SH by a given factor. |
| [operator +](Rendering.SphericalHarmonicsL2-operator_add.md) | Adds two spherical harmonics. |
| [operator ==](Rendering.SphericalHarmonicsL2-operator_eq.md) | Returns true if the spherical harmonics are equal. |
