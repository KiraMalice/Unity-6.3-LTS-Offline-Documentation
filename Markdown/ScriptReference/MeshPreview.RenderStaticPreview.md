---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshPreview.RenderStaticPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshPreview.RenderStaticPreview.html"
source_sha256: fa6613b1721f280391353ce5ad26ffab5de9da2b9d20ba48ce8bcf92c2c2ea0c
---

# [MeshPreview](MeshPreview.md).RenderStaticPreview

## Declaration

```csharp
public Texture2D RenderStaticPreview(int width,
int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width to render the texture. |
| height | The height to render the texture. |

### Returns

**Texture2D**
Returns a rendered texture of the current mesh with default settings.

### Description

Creates a texture preview to override [Editor.RenderStaticPreview](Editor.RenderStaticPreview.md). The current [mesh](MeshPreview-mesh.md) will be drawn.
