---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetMeshData.html"
source_sha256: ac7d12bbbe23fb6015ef59621ce6b91e85ca11874f6d80f936e739615c606bdf
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection.GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md).SetMeshData

## Declaration

```csharp
public void SetMeshData(Mesh mesh,
int submesh,
Renderer renderer = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | Mesh to get the submesh data and topology from. |
| submesh | Submesh index within `mesh` to get the vertexAttributes from. |
| renderer | Renderer to get the forceCullMode and negativeScale data from. |

### Description

Sets the relevant graphics state fields according to data from the provided submesh and renderer.
