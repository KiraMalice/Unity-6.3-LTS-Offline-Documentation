---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttributeDescriptor-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttributeDescriptor-ctor.html"
source_sha256: a6f9c0d4388500fbefec7befc89c3279ae90d6fd05d0da36a2e2af754c8faa64
---

# VertexAttributeDescriptor Constructor

## Declaration

```csharp
public VertexAttributeDescriptor(Rendering.VertexAttribute attribute,
Rendering.VertexAttributeFormat format,
int dimension,
int stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attribute | The [VertexAttribute](Rendering.VertexAttribute.md). |
| format | Format of the vertex attribute. Default is [VertexAttributeFormat.Float32](Rendering.VertexAttributeFormat.Float32.md). |
| dimension | Dimensionality of the vertex attribute (1 to 4). Default is 3. |
| stream | Vertex buffer stream that the attribute should be placed in. Default is 0. |

### Description

Create a [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md) structure.

Additional resources: [Mesh.SetVertexBufferParams](Mesh.SetVertexBufferParams.md), [Mesh.GetVertexAttributes](Mesh.GetVertexAttributes.md).
