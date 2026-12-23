---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.DrawProceduralIndirectNow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.DrawProceduralIndirectNow.html"
source_sha256: 4221bd5f407c003cf71779ea5435e486b5fe351b7b4ece7664063fafed0755a6
---

# [Graphics](Graphics.md).DrawProceduralIndirectNow

## Declaration

```csharp
public static void DrawProceduralIndirectNow(MeshTopology topology,
ComputeBuffer bufferWithArgs,
int argsOffset);
```

## Declaration

```csharp
public static void DrawProceduralIndirectNow(MeshTopology topology,
GraphicsBuffer bufferWithArgs,
int argsOffset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| topology | Topology of the procedural geometry. |
| bufferWithArgs | Buffer with draw arguments. |
| argsOffset | Byte offset where in the buffer the draw arguments are. |

### Description

Draws procedural geometry on the GPU.

DrawProceduralIndirectNow does a draw call on the GPU, without any vertex or index buffers. If the shader requires vertex buffers, one of the following occurs depending on platform:
- If the vertex buffer is declared but the compiler can optimize it away, the normal DrawProcedural call occurs.
- If the compiler is not able to optimize the vertex buffer declaration away, the draw call will be converted into a normal mesh drawing call with emulated vertex buffers injected.  
  
 The latter option has performance overhead so it is recommended not to declare vertex inputs in shaders when using DrawProceduralIndirectNow.  
  
This function only works on platforms that support [compute shaders](../Manual/class-ComputeShader.md).  
  
The amount of geometry to draw is read from a [ComputeBuffer](ComputeBuffer.md). Typical use case is generating an arbitrary amount of data from a [ComputeShader](ComputeShader.md) and then rendering that, without requiring a readback to the CPU.  
  
This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Buffer with arguments, `bufferWithArgs`, has to have four integer numbers at given `argsOffset` offset:
vertex count per instance, instance count, start vertex location, and start instance location.
This maps to Direct3D11 DrawInstancedIndirect and equivalent functions on other graphics APIs. On OpenGL versions before 4.2 and all OpenGL ES versions that support indirect draw, the last argument is reserved and therefore must be zero.  
  
Note that this call executes immediately, similar to [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md). It uses the currently set render target, transformation matrices and shader pass.  
  
There's also similar functionality in CommandBuffers, see [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md).  
  
Additional resources: [Graphics.DrawProceduralNow](Graphics.DrawProceduralNow.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md).

---

## Declaration

```csharp
public static void DrawProceduralIndirectNow(MeshTopology topology,
GraphicsBuffer indexBuffer,
ComputeBuffer bufferWithArgs,
int argsOffset);
```

## Declaration

```csharp
public static void DrawProceduralIndirectNow(MeshTopology topology,
GraphicsBuffer indexBuffer,
GraphicsBuffer bufferWithArgs,
int argsOffset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| topology | Topology of the procedural geometry. |
| indexBuffer | Index buffer used to submit vertices to the GPU. |
| bufferWithArgs | Buffer with draw arguments. |
| argsOffset | Byte offset where in the buffer the draw arguments are. |

### Description

Draws procedural geometry on the GPU.

DrawProceduralIndirectNow does a draw call on the GPU, without a vertex buffer. If the shader requires vertex buffers, one of the following occurs depending on platform:
- If the vertex buffer is declared but the compiler can optimize it away, the normal DrawProcedural call occurs.
- If the compiler is not able to optimize the vertex buffer declaration away, the draw call will be converted into a normal mesh drawing call with emulated vertex buffers injected.  
  
 The latter option has performance overhead so it is recommended not to declare vertex inputs in shaders when using DrawProceduralIndirectNow.
The amount of geometry to draw is read from a [ComputeBuffer](ComputeBuffer.md). Typical use case is generating an arbitrary amount of data from a [ComputeShader](ComputeShader.md) and then rendering that, without requiring a readback to the CPU.  
  
This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Buffer with arguments, `bufferWithArgs`, has to have five integer numbers at given `argsOffset` offset:
index count per instance, instance count, start index location, base vertex location, and start instance location.
This maps to Direct3D11 DrawIndexedInstancedIndirect and equivalent functions on other graphics APIs. On OpenGL versions before 4.2 and all OpenGL ES versions that support indirect draw, the last argument is reserved and therefore must be zero.  
  
Note that this call executes immediately, similar to [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md). It uses the currently set render target, transformation matrices and shader pass.  
  
There's also similar functionality in CommandBuffers, see [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md).  
  
Additional resources: [Graphics.DrawProceduralNow](Graphics.DrawProceduralNow.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md).
