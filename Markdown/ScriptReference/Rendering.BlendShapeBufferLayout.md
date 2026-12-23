---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BlendShapeBufferLayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BlendShapeBufferLayout.html"
source_sha256: 2f990ad39589c7f2cf74fda49577e3e8d336407af6d3f3e2ac4bd3cf28159db1
---

# BlendShapeBufferLayout

enumeration

## Declaration

```csharp

```

### Description

Determines the data that Unity returns when you call [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md).

When you call `Mesh.GetBlendShapeBuffer`, you can access one of two buffers containing blend shape vertices. Use this value to determine which buffer to access. The default is [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md).  
  
Additional resources: [Mesh data: blend shapes](../Manual/AnatomyofaMesh.md#blend-shapes.html), [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md).

### Properties

| Property | Description |
| --- | --- |
| [PerShape](Rendering.BlendShapeBufferLayout.PerShape.md) | Use this enum to get the blend shape data in blend shape order. |
| [PerVertex](Rendering.BlendShapeBufferLayout.PerVertex.md) | Order the data by mesh vertex. |
