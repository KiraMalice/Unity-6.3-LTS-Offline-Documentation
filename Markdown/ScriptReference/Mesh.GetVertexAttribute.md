---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetVertexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetVertexAttribute.html"
source_sha256: 7d8993c91b727bf6f88ec8ae541498ede6d3b3a5656c157c998c087fbb20379e
---

# [Mesh](Mesh.md).GetVertexAttribute

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.VertexAttributeDescriptor GetVertexAttribute(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The vertex attribute index (0 to [vertexAttributeCount](Mesh-vertexAttributeCount.md)-1). |

### Returns

**VertexAttributeDescriptor**
Information about the vertex attribute.

### Description

Returns information about a vertex attribute based on its index.

This function can be used together with [vertexAttributeCount](Mesh-vertexAttributeCount.md) to query information about vertex attributes that
are present in the mesh, without needing any managed allocations.  
  
Additional resources: [vertexAttributeCount](Mesh-vertexAttributeCount.md), [GetVertexAttributes](Mesh.GetVertexAttributes.md), [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).
