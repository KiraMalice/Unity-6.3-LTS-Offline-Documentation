---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawRenderer.html"
source_sha256: a95d716f67dd71c38c8650eba0fee0a0701fc2d21341be836084b7d24e196828
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawRenderer

## Declaration

```csharp
public void DrawRenderer(Renderer renderer,
Material material,
int submeshIndex = 0,
int shaderPass = -1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | Renderer to draw. |
| material | Material to use. |
| submeshIndex | Which subset of the mesh to render. |
| shaderPass | Which pass of the shader to use (default is -1, which renders all passes). |

### Description

Add a "draw renderer" command.

Note that the rendered mesh will not have any lighting related shader data (light colors, directions, shadows, light and reflection probes etc.) set up. If the shader used by the material uses any lighting related variables, the results are undefined.  
  
Additional resources: [DrawMesh](Rendering.CommandBuffer.DrawMesh.md).
