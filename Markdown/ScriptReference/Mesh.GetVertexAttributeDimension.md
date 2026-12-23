---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetVertexAttributeDimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetVertexAttributeDimension.html"
source_sha256: c6ac9f0b53104edfa58ee2fd3c1988d46692e0dcd7b25304b003625241a3188c
---

# [Mesh](Mesh.md).GetVertexAttributeDimension

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int GetVertexAttributeDimension(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | Vertex data attribute to check for. |

### Returns

**int**
Dimensionality of the data attribute, or zero if it is not present.

### Description

Get dimension of a specific vertex data attribute on this Mesh.

Meshes usually use a known format for data layout, for example, a position is always a 3-component Vector, and a tangent is always a 4-component Vector. But, in some cases (usually regarding texture coordinates), the data layout can be of different dimensionality. For example, [SetUVs](Mesh.SetUVs.md) accepts either a 2D, 3D or 4D texture coordinates. You can use this function to query this layout.  
  
Additional resources: [VertexAttribute](Rendering.VertexAttribute.md), [HasVertexAttribute](Mesh.HasVertexAttribute.md), [GetVertexAttributeFormat](Mesh.GetVertexAttributeFormat.md), [GetVertexAttributes](Mesh.GetVertexAttributes.md).
