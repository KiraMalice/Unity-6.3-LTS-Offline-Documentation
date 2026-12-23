---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawProceduralIndirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawProceduralIndirect.html"
source_sha256: f3d7f7e7dd230410392337e9a34157db8c1bb45024c9bb4fde994725f33c80e2
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawProceduralIndirect

## Declaration

```csharp
public void DrawProceduralIndirect(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
ComputeBuffer bufferWithArgs,
int argsOffset,
MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void DrawProceduralIndirect(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
ComputeBuffer bufferWithArgs,
int argsOffset);
```

## Declaration

```csharp
public void DrawProceduralIndirect(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
ComputeBuffer bufferWithArgs);
```

## Declaration

```csharp
public void DrawProceduralIndirect(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
GraphicsBuffer bufferWithArgs,
int argsOffset,
MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void DrawProceduralIndirect(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
GraphicsBuffer bufferWithArgs,
int argsOffset);
```

## Declaration

```csharp
public void DrawProceduralIndirect(Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
GraphicsBuffer bufferWithArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| matrix | Transformation matrix to use. |
| material | Material to use. |
| shaderPass | Which pass of the shader to use (or -1 for all passes). |
| topology | Topology of the procedural geometry. |
| properties | Additional material properties to apply just before rendering. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |
| bufferWithArgs | Buffer with draw arguments. |
| argsOffset | Byte offset where in the buffer the draw arguments are. |

### Description

Add a "draw procedural geometry" command.

When the command buffer executes, this will do a draw call on the GPU, without any vertex or index buffers.
The amount of geometry to draw is read from a [ComputeBuffer](ComputeBuffer.md). Typical use case is generating an arbitrary amount of data from a [ComputeShader](ComputeShader.md) and then rendering that, without requiring a readback to the CPU.  
  
This is only useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Buffer with arguments, `bufferWithArgs`, has to have four integer numbers at given `argsOffset` offset:
vertex count per instance, instance count, start vertex location, and start instance location.
This maps to Direct3D11 DrawInstancedIndirect and equivalent functions on other graphics APIs. On OpenGL versions before 4.2 and all OpenGL ES versions that support indirect draw, the last argument is reserved and therefore must be zero.  
  
In the vertex shader, you'd typically use SV\_VertexID and SV\_InstanceID input variables to fetch data from some buffers.  
  
Additional resources: [DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md), [MaterialPropertyBlock](MaterialPropertyBlock.md), [Graphics.DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md).

---

## Declaration

```csharp
public void DrawProceduralIndirect(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
ComputeBuffer bufferWithArgs,
int argsOffset,
MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void DrawProceduralIndirect(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
ComputeBuffer bufferWithArgs,
int argsOffset);
```

## Declaration

```csharp
public void DrawProceduralIndirect(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
ComputeBuffer bufferWithArgs);
```

## Declaration

```csharp
public void DrawProceduralIndirect(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
GraphicsBuffer bufferWithArgs,
int argsOffset,
MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void DrawProceduralIndirect(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
GraphicsBuffer bufferWithArgs,
int argsOffset);
```

## Declaration

```csharp
public void DrawProceduralIndirect(GraphicsBuffer indexBuffer,
Matrix4x4 matrix,
Material material,
int shaderPass,
MeshTopology topology,
GraphicsBuffer bufferWithArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indexBuffer | Index buffer used to submit vertices to the GPU. |
| matrix | Transformation matrix to use. |
| material | Material to use. |
| shaderPass | Which pass of the shader to use (or -1 for all passes). |
| topology | Topology of the procedural geometry. |
| bufferWithArgs | Buffer with draw arguments. |
| argsOffset | Byte offset where in the buffer the draw arguments are. |
| properties | Additional material properties to apply just before rendering. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |

### Description

Add a "draw procedural geometry" command.

When the command buffer executes, this will do a draw call on the GPU, without a vertex buffer.
The amount of geometry to draw is read from a [ComputeBuffer](ComputeBuffer.md). Typical use case is generating an arbitrary amount of data from a [ComputeShader](ComputeShader.md) and then rendering that, without requiring a readback to the CPU.  
  
This is only useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Buffer with arguments, `bufferWithArgs`, has to have five integer numbers at given `argsOffset` offset:
index count per instance, instance count, start index location, base vertex location, and start instance location.
This maps to Direct3D11 DrawIndexedInstancedIndirect and equivalent functions on other graphics APIs. On OpenGL versions before 4.2 and all OpenGL ES versions that support indirect draw, the last argument is reserved and therefore must be zero.  
  
In the vertex shader, you'd typically use SV\_VertexID and SV\_InstanceID input variables to fetch data from some buffers.  
  
Additional resources: [DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md), [MaterialPropertyBlock](MaterialPropertyBlock.md), [Graphics.DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md).
