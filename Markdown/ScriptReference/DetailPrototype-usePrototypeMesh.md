---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailPrototype-usePrototypeMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailPrototype-usePrototypeMesh.html"
source_sha256: 44f39417f87f2096b85dad8a77146b3bedb18867b9485eeacacd40a2e656d612
---

# [DetailPrototype](DetailPrototype.md).usePrototypeMesh

## Declaration

```csharp
public bool usePrototypeMesh;
```

### Description

Indicates whether this detail prototype uses the Mesh object from the GameObject specified by [prototype](DetailPrototype-prototype.md).

If [renderMode](DetailPrototype-renderMode.md) is [DetailRenderMode.Grass](DetailRenderMode.Grass.md), you can set this value to either `true` or `false`. However, if [renderMode](DetailPrototype-renderMode.md) is [DetailRenderMode.GrassBillboard](DetailRenderMode.GrassBillboard.md), you must set this value to `false`. And if [renderMode](DetailPrototype-renderMode.md) is [DetailRenderMode.VertexLit](DetailRenderMode.VertexLit.md), you must set this value to `true`. Otherwise, this detail prototype won't render.
