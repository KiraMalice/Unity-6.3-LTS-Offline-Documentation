---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetVertexAttributeFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetVertexAttributeFormat.html"
source_sha256: a43ac67fb31a432529fd8cbb518fcdc16512dcbfa9446fce11be393689023116
---

# [Mesh](Mesh.md).GetVertexAttributeFormat

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.VertexAttributeFormat GetVertexAttributeFormat(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | Vertex data attribute to check for. |

### Returns

**VertexAttributeFormat**
Format of the data attribute.

### Description

Get format of a specific vertex data attribute on this Mesh.

Meshes usually use a known format for data layout, for example, a normal is a [Vector3](Vector3.md) by default. But meshes can use different vertex
data formats, for example [colors32](Mesh-colors32.md) and [colors](Mesh-colors.md) set up vertex color in different formats. You can use this function to query this format.  
  
Additional resources: [VertexAttribute](Rendering.VertexAttribute.md), [HasVertexAttribute](Mesh.HasVertexAttribute.md), [GetVertexAttributeDimension](Mesh.GetVertexAttributeDimension.md), [GetVertexAttributes](Mesh.GetVertexAttributes.md).
