---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawMesh.html"
source_sha256: 5d0f7dabdc9311576f8290fc8eb036495b15fa095e112e7646d9af9b61bd1c23
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawMesh

## Declaration

```csharp
public void DrawMesh(Mesh mesh,
Matrix4x4 matrix,
Material material,
int submeshIndex = 0,
int shaderPass = -1,
MaterialPropertyBlock properties = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | Mesh to draw. |
| matrix | Transformation matrix to use. |
| material | Material to use. |
| submeshIndex | Which subset of the mesh to render. |
| shaderPass | Which pass of the shader to use (default is -1, which renders all passes). |
| properties | Additional Material properties to apply onto the Material just before this Mesh is drawn. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |

### Description

Add a "draw mesh" command.

Note that the rendered mesh will not have any lighting related shader data (light colors, directions, shadows, light and reflection probes etc.) set up. If the shader used by the material uses any lighting related variables, the results are undefined.  
  
Additional resources: [DrawRenderer](Rendering.CommandBuffer.DrawRenderer.md), [MaterialPropertyBlock](MaterialPropertyBlock.md).
