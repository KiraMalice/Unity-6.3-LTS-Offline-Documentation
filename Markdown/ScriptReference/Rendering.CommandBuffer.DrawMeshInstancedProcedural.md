---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawMeshInstancedProcedural.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawMeshInstancedProcedural.html"
source_sha256: 906bdc35242bc43e8b62c4be86ff15f1bddaabde6d86148d4fc61a2154a0b38b
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawMeshInstancedProcedural

## Declaration

```csharp
public void DrawMeshInstancedProcedural(Mesh mesh,
int submeshIndex,
Material material,
int shaderPass,
int count,
MaterialPropertyBlock properties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The [Mesh](Mesh.md) to draw. |
| submeshIndex | Which subset of the mesh to draw. This only applies to meshes that are composed of several materials. |
| material | [Material](Material.md) to use. |
| shaderPass | Which pass of the shader to use, or -1 which renders all passes. |
| count | The number of instances to be drawn. |
| properties | Additional Material properties to apply onto the Material just before this Mesh is drawn. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |

### Description

Add a "draw mesh with instancing" command.  
  
Draw a mesh using Procedural Instancing. This is similar to [Graphics.DrawMeshInstancedIndirect](Graphics.DrawMeshInstancedIndirect.md), except that when the instance count is known from script, it can be supplied directly using this method, rather than via a ComputeBuffer.
If [Material.enableInstancing](Material-enableInstancing.md) is false, the command logs an error and skips rendering each time the command is executed; the command does not immediately fail and throw an exception.  
  
InvalidOperationException will be thrown if the current platform doesn't support this API (for example, if GPU instancing is not available). See [SystemInfo.supportsInstancing](SystemInfo-supportsInstancing.md).

Additional resources: [DrawMesh](Rendering.CommandBuffer.DrawMesh.md), [Graphics.DrawMeshInstancedProcedural](Graphics.DrawMeshInstancedProcedural.md), [MaterialPropertyBlock](MaterialPropertyBlock.md).
