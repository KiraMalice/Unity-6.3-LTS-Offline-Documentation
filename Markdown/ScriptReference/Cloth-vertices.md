---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-vertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-vertices.html"
source_sha256: 6b03e4d3fb0e2947866dc043afc7500dabb5ae98de20d1c6d75db8b58b7e62fd
---

# [Cloth](Cloth.md).vertices

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public Vector3[] vertices;
```

### Description

The current vertex positions of the cloth object.

This gives you read access to the vertex positions of the cloth object, so you can analyse it's current simulation state.
Note that the vertex indices may not necessarily correspond to the indices of the source mesh - especially when triangle stripping
or UV seams are used in the source mesh (ie, multiple indices for the same vertex), cloth vertices will be different, as the cloth
simulation only uses a single index for each vertex.
