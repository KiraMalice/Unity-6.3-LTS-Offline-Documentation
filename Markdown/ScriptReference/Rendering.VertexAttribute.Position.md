---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.Position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.Position.html"
source_sha256: bc52a56afd8fbc8ca5ecc2ec2dc0e4b1fa28c89395c8aece24ddf121698ac9cb
---

# [VertexAttribute](Rendering.VertexAttribute.md).Position

## Declaration

```csharp

```

### Description

The location of the vertex in space.

Meshes require this attribute for rendering.  
  
Positions are commonly represented using the [Vector3](Vector3.md) format, which consists of three 32-bit floating-point values, resulting in 12 bytes per vertex. If [vertex compression](../Manual/configure-vertex-compression.md) is applied to this attribute, each component is compressed to 16-bit floating point values, reducing the total to 6 bytes per vertex.  
  
This attribute corresponds to the `POSITION` semantic in the HLSL shading language.  
  
You can access vertex positions using methods such as [Mesh.GetVertices](Mesh.GetVertices.md) and [Mesh.SetVertices](Mesh.SetVertices.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
