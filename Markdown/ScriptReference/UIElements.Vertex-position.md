---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Vertex-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Vertex-position.html"
source_sha256: c4dde9b3547d829653d66600633d0f36f4585d8782018c7cdfa27ddb105e7288
---

# [Vertex](UIElements.Vertex.md).position

## Declaration

```csharp
public Vector3 position;
```

### Description

Describes the vertex's position.

Note this value is a [Vector3](Vector3.md). If the vertex represents flat UI geometry, set the z component of this position field to [Vertex.nearZ](UIElements.Vertex-nearZ.md). The position value is relative to the [VisualElement](UIElements.VisualElement.md)'s local rectangle top-left corner. The coordinate system is X+ to the right, and Y+ goes down. The unit of position is [VisualElement](UIElements.VisualElement.md) points. When the vertices are indexed, the triangles described must follow clock-wise winding order given that Y+ goes down.
