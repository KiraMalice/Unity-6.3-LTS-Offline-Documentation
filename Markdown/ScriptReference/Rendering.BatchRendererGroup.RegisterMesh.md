---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.RegisterMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.RegisterMesh.html"
source_sha256: 9ade06ab5e8673c10a5b9b1561d20b7b0cdf1823071622b791086c3e70f1d8ca
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).RegisterMesh

## Declaration

```csharp
public Rendering.BatchMeshID RegisterMesh(Mesh mesh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | Unity mesh. |

### Returns

**BatchMeshID**
BatchRendererGroup mesh ID.

### Description

Registers a mesh in `BatchRendererGroup` and returns its `BatchMeshID`. Each registration of a specific mesh increases its number of owners by 1.
