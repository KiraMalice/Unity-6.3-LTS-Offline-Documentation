---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.Color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.Color.html"
source_sha256: dea4bde0079af82c7e2711520e1f41edd8456d755320a929bd16f5cfa3bdba5c
---

# [VertexAttribute](Rendering.VertexAttribute.md).Color

## Declaration

```csharp

```

### Description

The color of the vertex, using the [Color](Color.md) or [Color32](Color32.md) format.

This attribute is optional. You can use it for shading, tinting, gradients, or other custom effects in your materials.  
  
Colors are commonly represented using the [Color32](Color32.md) format, which consists of four 8-bit unsigned integer values (red, green, blue, and alpha), resulting in 4 bytes per vertex. If more precision is needed, you can use the [Color](Color.md) format, which represents each channel with a 32-bit floating-point value, resulting in 16 bytes per vertex.  
  
This attribute corresponds to the `COLOR` semantic in the HLSL shading language.  
  
You can access vertex colors using methods such as [Mesh.GetColors](Mesh.GetColors.md) and [Mesh.SetColors](Mesh.SetColors.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
