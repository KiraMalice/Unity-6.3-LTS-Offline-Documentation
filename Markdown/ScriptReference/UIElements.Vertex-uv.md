---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Vertex-uv.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Vertex-uv.html"
source_sha256: 37b2cd894948170b4afd38defdcef99de08676e0e57874c15e26aa5500478d87
---

# [Vertex](UIElements.Vertex.md).uv

## Declaration

```csharp
public Vector2 uv;
```

### Description

The UV coordinate of the vertex.

This is used to sample the required region of the associated texture if any. Values outside the range 0..1 are currently not supported and could lead to undefined results.
