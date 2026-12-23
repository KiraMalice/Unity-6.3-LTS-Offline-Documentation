---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawProcedural.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawProcedural.html"
source_sha256: 6e23c90c2f3fbaedf168bd1047ab377964a2f555029571610061aee14dbae280
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawProcedural

## Declaration

```csharp
public void DrawProcedural(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
int vertexCount,
int instanceCount = 1,
MaterialPropertyBlock properties = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| matrix | Transformation matrix to use. |
| material | Material to use. |
| shaderPass | Which pass of the shader to use (or -1 for all passes). |
| topology | Topology of the procedural geometry. |
| vertexCount | Vertex count to render. |
| instanceCount | Instance count to render. |
| properties | Additional material properties to apply just before rendering. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |

### Description

Add a "draw procedural geometry" command.

When the command buffer executes, this will do a draw call on the GPU, without any vertex or index buffers. This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
In the vertex shader, you'd typically use the SV\_VertexID and SV\_InstanceID input variables to fetch data from some buffers.  
  
Note that the draw call will not have any lighting related shader data (light colors, directions, shadows, light and reflection probes etc.) set up. If the shader used by the material uses any lighting related variables, the results are undefined.  
  
Additional resources: [DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md), [MaterialPropertyBlock](MaterialPropertyBlock.md), [Graphics.DrawProcedural](Graphics.DrawProcedural.md).

---

## Declaration

```csharp
public void DrawProcedural(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
int indexCount,
int instanceCount,
MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void DrawProcedural(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
int indexCount,
int instanceCount);
```

## Declaration

```csharp
public void DrawProcedural(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
int indexCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| matrix | Transformation matrix to use. |
| material | Material to use. |
| shaderPass | Which pass of the shader to use (or -1 for all passes). |
| topology | Topology of the procedural geometry. |
| indexCount | Index count to render. |
| instanceCount | Instance count to render. |
| indexBuffer | The index buffer used to submit vertices to the GPU. |
| properties | Additional material properties to apply just before rendering. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |

### Description

Add a "draw procedural geometry" command.

When the command buffer executes, this will do a draw call on the GPU, without a vertex buffer. This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
In the vertex shader, you'd typically use the SV\_VertexID and SV\_InstanceID input variables to fetch data from some buffers.  
  
Additional resources: [DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md), [MaterialPropertyBlock](MaterialPropertyBlock.md), [Graphics.DrawProcedural](Graphics.DrawProcedural.md).
