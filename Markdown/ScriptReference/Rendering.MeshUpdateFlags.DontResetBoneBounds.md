---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MeshUpdateFlags.DontResetBoneBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MeshUpdateFlags.DontResetBoneBounds.html"
source_sha256: 58316904e578370307a1d0e111f50afcbfa53fc01f68b7338b4aaa42262d420c
---

# [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).DontResetBoneBounds

## Declaration

```csharp

```

### Description

Indicates that Unity should not reset skinned mesh bone bounds when you modify Mesh data using [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md) or [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).

When you modify Skinned Mesh vertex position or index buffer data, Unity's default behaviour is to reset the internal data structure that contains the cached bounding boxes of each bone, and then recalculate these bounds from the
new vertex and index buffer data.  
  
You can make Unity skip this behaviour by using the `MeshUpdateFlags.DontResetBoneBounds` flag. This can be beneficial to performance when you know that many mesh modifications will happen before the bone bounds need an update, or when you know that bone bounds do not need to be recalculated.  
  
You can use this flag with the [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md) and [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md) methods.
