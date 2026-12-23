---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-normals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-normals.html"
source_sha256: 378afedf83e14e77208d72df119e5ce07bf4665f9f42582bd765c5c06f427794
---

# [Cloth](Cloth.md).normals

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public Vector3[] normals;
```

### Description

The current normals of the cloth object.

This gives you read access to the normals of the cloth object, so you can analyse it's current simulation state.
Note that the normal indices may not necessarily correspond to the indices of the source mesh - especially when triangle stripping
or UV seams are used in the source mesh (ie, multiple indices for the same vertex), cloth vertices will be different, as the cloth
simulation only uses a single index for each vertex.
