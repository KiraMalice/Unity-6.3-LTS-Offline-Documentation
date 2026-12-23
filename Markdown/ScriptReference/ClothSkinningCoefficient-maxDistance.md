---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClothSkinningCoefficient-maxDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClothSkinningCoefficient-maxDistance.html"
source_sha256: 78b7e5288840f262e7c9236e32bce20ed72e61a653431656fae835359a2ff1da
---

# [ClothSkinningCoefficient](ClothSkinningCoefficient.md).maxDistance

## Declaration

```csharp
public float maxDistance;
```

### Description

Distance a vertex is allowed to travel from the skinned mesh vertex position.

The Cloth component makes sure
that the cloth vertices stay within maxDistance from the skinned mesh vertex positions.
If maxDistance is zero, the vertex is not simulated but set to the skinned mesh vertex position.
This behavior is useful for attaching the cloth vertex to the skin of an animated character.
Default: 0.2
Range: [0, inf).
