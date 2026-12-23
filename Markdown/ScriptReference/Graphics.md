---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.html"
source_sha256: dafffa4b1be7cb576015ce18c44d33f20a1dd8e1437a00e98cc47c037a25422a
---

# Graphics

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Raw interface to Unity's drawing functions.

This is the high-level shortcut into the optimized mesh drawing functionality of Unity.

### Static Properties

| Property | Description |
| --- | --- |
| [activeColorBuffer](Graphics-activeColorBuffer.md) | Currently active color buffer (Read Only). |
| [activeColorGamut](Graphics-activeColorGamut.md) | Returns the currently active color gamut. |
| [activeDepthBuffer](Graphics-activeDepthBuffer.md) | Currently active depth/stencil buffer (Read Only). |
| [activeTier](Graphics-activeTier.md) | The GraphicsTier for the current device. |
| [minOpenGLESVersion](Graphics-minOpenGLESVersion.md) | The minimum OpenGL ES version. The value is specified in PlayerSettings. |
| [preserveFramebufferAlpha](Graphics-preserveFramebufferAlpha.md) | True when rendering over native UI is enabled in Player Settings (readonly). |

### Static Methods

| Method | Description |
| --- | --- |
| [Blit](Graphics.Blit.md) | Uses a shader to copy the pixel data from a texture into a render target. |
| [BlitMultiTap](Graphics.BlitMultiTap.md) | Copies source texture into destination, for multi-tap shader. |
| [ClearRandomWriteTargets](Graphics.ClearRandomWriteTargets.md) | Unset random write targets for Shader Model 4.5 level pixel shaders. |
| [ConvertTexture](Graphics.ConvertTexture.md) | Copies the pixel data from one texture, converts the data into a different format, and copies it into another texture. |
| [CopyBuffer](Graphics.CopyBuffer.md) | Copies the contents of one GraphicsBuffer into another. |
| [CopyTexture](Graphics.CopyTexture.md) | Copies pixel data from one texture to another. |
| [CreateAsyncGraphicsFence](Graphics.CreateAsyncGraphicsFence.md) | Shortcut for calling Graphics.CreateGraphicsFence with GraphicsFenceType.AsyncQueueSynchronisation as the first parameter. |
| [CreateGraphicsFence](Graphics.CreateGraphicsFence.md) | Creates a GraphicsFence. |
| [DrawMesh](Graphics.DrawMesh.md) | Draw a mesh. |
| [DrawMeshInstanced](Graphics.DrawMeshInstanced.md) | Draws the same mesh multiple times using GPU instancing. |
| [DrawMeshInstancedIndirect](Graphics.DrawMeshInstancedIndirect.md) | This function is now obsolete. Use Graphics.RenderMeshIndirect instead. Draws the same mesh multiple times using GPU instancing. |
| [DrawMeshInstancedProcedural](Graphics.DrawMeshInstancedProcedural.md) | This function is now obsolete. Use Graphics.RenderMeshPrimitives instead. Draws the same mesh multiple times using GPU instancing. This is similar to Graphics.DrawMeshInstancedIndirect, except that when the instance count is known from script, it can be supplied directly using this method, rather than via a ComputeBuffer. |
| [DrawMeshNow](Graphics.DrawMeshNow.md) | Draw a mesh immediately. |
| [DrawProcedural](Graphics.DrawProcedural.md) | This function is now obsolete. For non-indexed rendering, use Graphics.RenderPrimitives instead. For indexed rendering, use Graphics.RenderPrimitivesIndexed. Draws procedural geometry on the GPU. |
| [DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md) | Draws procedural geometry on the GPU. |
| [DrawProceduralIndirectNow](Graphics.DrawProceduralIndirectNow.md) | Draws procedural geometry on the GPU. |
| [DrawProceduralNow](Graphics.DrawProceduralNow.md) | Draws procedural geometry on the GPU. |
| [DrawTexture](Graphics.DrawTexture.md) | Draw a texture in screen coordinates. |
| [ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md) | Execute a command buffer. |
| [ExecuteCommandBufferAsync](Graphics.ExecuteCommandBufferAsync.md) | Executes a command buffer on an async compute queue with the queue selected based on the ComputeQueueType parameter passed. |
| [RenderMesh](Graphics.RenderMesh.md) | Renders a mesh with given rendering parameters. |
| [RenderMeshIndirect](Graphics.RenderMeshIndirect.md) | Renders multiple instances of a mesh using GPU instancing and rendering command arguments from argsBuffer. |
| [RenderMeshInstanced](Graphics.RenderMeshInstanced.md) | Renders multiple instances of a mesh using GPU instancing. |
| [RenderMeshPrimitives](Graphics.RenderMeshPrimitives.md) | Renders multiple instances of a Mesh using GPU instancing and a custom shader. |
| [RenderPrimitives](Graphics.RenderPrimitives.md) | Renders non-indexed primitives with GPU instancing and a custom shader. |
| [RenderPrimitivesIndexed](Graphics.RenderPrimitivesIndexed.md) | Renders indexed primitives with GPU instancing and a custom shader. |
| [RenderPrimitivesIndexedIndirect](Graphics.RenderPrimitivesIndexedIndirect.md) | Renders indexed primitives with GPU instancing and a custom shader with rendering command arguments from commandBuffer. |
| [RenderPrimitivesIndirect](Graphics.RenderPrimitivesIndirect.md) | Renders primitives with GPU instancing and a custom shader using rendering command arguments from argsBuffer. |
| [SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md) | Set random write target for Shader Model 4.5 level pixel shaders. |
| [SetRenderTarget](Graphics.SetRenderTarget.md) | Sets current render target. |
| [WaitOnAsyncGraphicsFence](Graphics.WaitOnAsyncGraphicsFence.md) | Instructs the GPU to pause processing of the queue until it passes through the GraphicsFence fence. |
