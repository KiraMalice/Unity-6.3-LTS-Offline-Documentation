---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.DrawProceduralIndirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.DrawProceduralIndirect.html"
source_sha256: b51d8f91770ef6d916ca00e74c2584efd8d9c8f36b4e828f504c8a94b1da6b03
---

# [Graphics](Graphics.md).DrawProceduralIndirect

## Declaration

```csharp
public static void DrawProceduralIndirect(Material material,
Bounds bounds,
MeshTopology topology,
GraphicsBuffer bufferWithArgs,
int argsOffset,
Camera camera,
MaterialPropertyBlock properties,
Rendering.ShadowCastingMode castShadows,
bool receiveShadows,
int layer);
```

## Declaration

```csharp
public static void DrawProceduralIndirect(Material material,
Bounds bounds,
MeshTopology topology,
ComputeBuffer bufferWithArgs,
int argsOffset,
Camera camera,
MaterialPropertyBlock properties,
Rendering.ShadowCastingMode castShadows,
bool receiveShadows,
int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | [Material](Material.md) to use. |
| bounds | The bounding volume surrounding the instances you intend to draw. |
| topology | Topology of the procedural geometry. |
| camera | If `null` (default), the mesh will be drawn in all cameras. Otherwise it will be rendered in the given Camera only. |
| bufferWithArgs | Buffer with draw arguments. |
| argsOffset | Byte offset where in the buffer the draw arguments are. |
| properties | Additional material properties to apply onto material just before this mesh will be drawn. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |
| castShadows | Determines whether the mesh can cast shadows. |
| receiveShadows | Determines whether the mesh can receive shadows. |
| layer | [Layer](../Manual/Layers.md) to use. |

### Description

Draws procedural geometry on the GPU.

This function is now obsolete. For non-indexed rendering, use RenderPrimitivesIndirect instead.
For indexed rendering, use RenderPrimitivesIndexedIndirect.  
  
This function only works on platforms that support [compute shaders](../Manual/class-ComputeShader.md).  
  
 DrawProceduralIndirect does a draw call on the GPU, without any vertex or index buffers. If the shader requires vertex buffers one of the following occurs depending on platform: If the vertex buffer is declared but compiler can optimize it away then the normal DrawProcedural call will occur. If the compiler is not able to optimize the vertex buffer declaration away then this will be converted into a normal mesh drawing call with emulated vertexbuffers injected. The latter option has performance overhead so it is recommended not to declare vertex inputs in shaders when using DrawProceduralIndirect.
The amount of geometry to draw is read from a [ComputeBuffer](ComputeBuffer.md). Typical use case is generating an arbitrary amount of data from a [ComputeShader](ComputeShader.md) and then rendering that, without requiring a readback to the CPU.  
  
This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Buffer with arguments, `bufferWithArgs`, has to have four integer numbers at given `argsOffset` offset:
vertex count per instance, instance count, start vertex location, and start instance location.
This maps to Direct3D11 DrawInstancedIndirect and equivalent functions on other graphics APIs. On OpenGL versions before 4.2 and all OpenGL ES versions that support indirect draw, the last argument is reserved and therefore must be zero.  
  
There's also similar functionality in CommandBuffers, see [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md).  
  
Additional resources: [Graphics.RenderPrimitivesIndirect](Graphics.RenderPrimitivesIndirect.md), [Graphics.RenderPrimitivesIndexedIndirect](Graphics.RenderPrimitivesIndexedIndirect.md), [Graphics.DrawProcedural](Graphics.DrawProcedural.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md).

---

## Declaration

```csharp
public static void DrawProceduralIndirect(Material material,
Bounds bounds,
MeshTopology topology,
GraphicsBuffer indexBuffer,
GraphicsBuffer bufferWithArgs,
int argsOffset,
Camera camera,
MaterialPropertyBlock properties,
Rendering.ShadowCastingMode castShadows,
bool receiveShadows,
int layer);
```

## Declaration

```csharp
public static void DrawProceduralIndirect(Material material,
Bounds bounds,
MeshTopology topology,
GraphicsBuffer indexBuffer,
ComputeBuffer bufferWithArgs,
int argsOffset,
Camera camera,
MaterialPropertyBlock properties,
Rendering.ShadowCastingMode castShadows,
bool receiveShadows,
int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | [Material](Material.md) to use. |
| bounds | The bounding volume surrounding the instances you intend to draw. |
| topology | Topology of the procedural geometry. |
| indexBuffer | Index buffer used to submit vertices to the GPU. |
| camera | If `null` (default), the mesh will be drawn in all cameras. Otherwise it will be rendered in the given Camera only. |
| bufferWithArgs | Buffer with draw arguments. |
| argsOffset | Byte offset where in the buffer the draw arguments are. |
| properties | Additional material properties to apply onto material just before this mesh will be drawn. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |
| castShadows | Determines whether the mesh can cast shadows. |
| receiveShadows | Determines whether the mesh can receive shadows. |
| layer | [Layer](../Manual/Layers.md) to use. |

### Description

Draws procedural geometry on the GPU.

DrawProceduralIndirect does a draw call on the GPU, without a vertex buffer.
The amount of geometry to draw is read from a [ComputeBuffer](ComputeBuffer.md). Typical use case is generating an arbitrary amount of data from a [ComputeShader](ComputeShader.md) and then rendering that, without requiring a readback to the CPU.  
  
This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Buffer with arguments, `bufferWithArgs`, has to have five integer numbers at given `argsOffset` offset:
index count per instance, instance count, start index location, base vertex location, and start instance location.
This maps to Direct3D11 DrawIndexedInstancedIndirect and equivalent functions on other graphics APIs. On OpenGL versions before 4.2 and all OpenGL ES versions that support indirect draw, the last argument is reserved and therefore must be zero.  
  
There's also similar functionality in CommandBuffers, see [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md).  
  
Additional resources: [Graphics.DrawProcedural](Graphics.DrawProcedural.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md).
