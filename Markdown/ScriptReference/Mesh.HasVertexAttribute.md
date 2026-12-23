---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.HasVertexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.HasVertexAttribute.html"
source_sha256: 43565a0079c353eec303b85b0cbb286328d01fcb220a36164f2980b6233cd77d
---

# [Mesh](Mesh.md).HasVertexAttribute

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public bool HasVertexAttribute(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | Vertex data attribute to check for. |

### Returns

**bool**
Returns true if the data attribute is present in the mesh.

### Description

Checks if a specific vertex data attribute exists on this Mesh.

Most of possible mesh vertex data attributes are optional, for example a mesh might contain only vertex positions, normals and one UV coordinate. HasVertexAttribute check for these attributes will return true in that case, and will return false for all other attributes.  
  
Additional resources: [VertexAttribute](Rendering.VertexAttribute.md), [GetVertexAttributeDimension](Mesh.GetVertexAttributeDimension.md), [GetVertexAttributes](Mesh.GetVertexAttributes.md).
