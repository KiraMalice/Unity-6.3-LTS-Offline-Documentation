---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.DrawProceduralNow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.DrawProceduralNow.html"
source_sha256: 87b85a31596dbdcdfe75d941388ab456fe594fca018c7b1e673eade72df4d3ae
---

# [Graphics](Graphics.md).DrawProceduralNow

## Declaration

```csharp
public static void DrawProceduralNow(MeshTopology topology,
int vertexCount,
int instanceCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| topology | Topology of the procedural geometry. |
| vertexCount | Vertex count to render. |
| instanceCount | Instance count to render. |

### Description

Draws procedural geometry on the GPU.

DrawProceduralNow does a draw call on the GPU, without any vertex or index buffers. If the shader requires vertex buffers, one of the following occurs depending on platform:
- If the vertex buffer is declared but the compiler can optimize it away, the normal DrawProcedural call occurs.
- If the compiler is not able to optimize the vertex buffer declaration away, the draw call will be converted into a normal mesh drawing call with emulated vertex buffers injected.  
  
 The latter option has performance overhead so it is recommended not to declare vertex inputs in shaders when using DrawProceduralNow.
This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read
arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Note that this call executes immediately, similar to [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md). It uses the currently set render target, transformation matrices and shader pass.  
  
There's also similar functionality in CommandBuffers, see [CommandBuffer.DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md).  
  
Additional resources: [Graphics.DrawProceduralIndirectNow](Graphics.DrawProceduralIndirectNow.md), [SystemInfo.supportsInstancing](SystemInfo-supportsInstancing.md).

---

## Declaration

```csharp
public static void DrawProceduralNow(MeshTopology topology,
GraphicsBuffer indexBuffer,
int indexCount,
int instanceCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| topology | Topology of the procedural geometry. |
| indexCount | Index count to render. |
| instanceCount | Instance count to render. |
| indexBuffer | Index buffer used to submit vertices to the GPU. |

### Description

Draws procedural geometry on the GPU.

DrawProceduralNow does a draw call on the GPU, without a vertex buffer.
This is mainly useful on [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level hardware where shaders can read arbitrary data from [ComputeBuffer](ComputeBuffer.md) buffers.  
  
Note that this call executes immediately, similar to [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md). It uses the currently set render target, transformation matrices and shader pass.  
  
There's also similar functionality in CommandBuffers, see [CommandBuffer.DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md).  
  
Additional resources: [Graphics.DrawProceduralIndirectNow](Graphics.DrawProceduralIndirectNow.md), [SystemInfo.supportsInstancing](SystemInfo-supportsInstancing.md).
