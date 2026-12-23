---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-vertexAttributes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-vertexAttributes.html"
source_sha256: 071454413a2337dcd9863a87fc78cf404376e2a7749d2edfe4433bb03b8f594e
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).vertexAttributes

## Declaration

```csharp
public VertexAttributeDescriptor[] vertexAttributes;
```

### Description

An array of vertex attributes that define the vertex format of [vertexBuffer](Rendering.RayTracingGeometryInstanceConfig-vertexBuffer.md).

The Position attribute is mandatory for building an acceleration structure. You can access other vertex attributes in shader code using helper functions from **UnityRayTracingMeshUtils.cginc** header.

```csharp
// Defining a vertex format that contains the position, the normal and texture coordinates attributes.
VertexAttributeDescriptor[] vertexDescs = new VertexAttributeDescriptor[3];
vertexDescs[0] = new VertexAttributeDescriptor(VertexAttribute.Position, VertexAttributeFormat.Float32, 3, 0);
vertexDescs[1] = new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.Float32, 3, 0);
vertexDescs[2] = new VertexAttributeDescriptor(VertexAttribute.TexCoord0, VertexAttributeFormat.Float32, 2, 0);
```

Unity supports the following Position attribute data formats for building acceleration structures:

- [VertexAttributeFormat.Float32](Rendering.VertexAttributeFormat.Float32.md)
- [VertexAttributeFormat.Float16](Rendering.VertexAttributeFormat.Float16.md)
- [VertexAttributeFormat.SNorm16](Rendering.VertexAttributeFormat.SNorm16.md)

The Position attribute must be part of vertex buffer stream 0.  
  
Additional resources: [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).
