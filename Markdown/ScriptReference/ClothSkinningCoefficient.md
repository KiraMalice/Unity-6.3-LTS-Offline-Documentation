---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClothSkinningCoefficient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClothSkinningCoefficient.html"
source_sha256: e7f6759da729077db858f32b40fea79ab61d59c84786c024d67487d7e3b35798
---

# ClothSkinningCoefficient

struct in
UnityEngine

/

Implemented in:[UnityEngine.ClothModule](UnityEngine.ClothModule.md)

## Declaration

```csharp

```

### Description

The ClothSkinningCoefficient struct is used to set up how a [Cloth](Cloth.md) component is allowed to move with respect to the [SkinnedMeshRenderer](SkinnedMeshRenderer.md) it is attached to.

This is set using the [Cloth.coefficients](Cloth-coefficients.md) property on the Cloth component, which is a
per-vertex array of ClothSkinningCoefficient structs. Typically, you will not set these values from code,
but instead, set them up in the editor which shows up when you look at the Cloth component in the inspector.

### Properties

| Property | Description |
| --- | --- |
| [collisionSphereDistance](ClothSkinningCoefficient-collisionSphereDistance.md) | Definition of a sphere a vertex is not allowed to enter. This allows collision against the animated cloth. |
| [maxDistance](ClothSkinningCoefficient-maxDistance.md) | Distance a vertex is allowed to travel from the skinned mesh vertex position. |
