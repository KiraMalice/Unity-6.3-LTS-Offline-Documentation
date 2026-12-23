---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer.CreateUIVertexStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer.CreateUIVertexStream.html"
source_sha256: ad781420126ce3d59376abb85cd58c9e3a6a818f01dbcbdd2a58a341ec136575
---

# [CanvasRenderer](CanvasRenderer.md).CreateUIVertexStream

## Declaration

```csharp
public static void CreateUIVertexStream(List<UIVertex> verts,
List<Vector3> positions,
List<Color32> colors,
List<Vector4> uv0S,
List<Vector4> uv1S,
List<Vector3> normals,
List<Vector4> tangents,
List<int> indices);
```

## Declaration

```csharp
public static void CreateUIVertexStream(List<UIVertex> verts,
List<Vector3> positions,
List<Color32> colors,
List<Vector4> uv0S,
List<Vector4> uv1S,
List<Vector4> uv2S,
List<Vector4> uv3S,
List<Vector3> normals,
List<Vector4> tangents,
List<int> indices);
```

### Description

Convert a set of vertex components into a stream of UIVertex.
