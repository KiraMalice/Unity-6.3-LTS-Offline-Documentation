---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.GetPreviousVertexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.GetPreviousVertexBuffer.html"
source_sha256: 35069963d60bd8601a8459f7338cbdf7e01bc9324f37ebd3519932f67286d281
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).GetPreviousVertexBuffer

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer GetPreviousVertexBuffer();
```

### Returns

**GraphicsBuffer**
The skinned mesh vertex buffer as a [GraphicsBuffer](GraphicsBuffer.md).

### Description

Retrieves a [GraphicsBuffer](GraphicsBuffer.md) that provides direct access to the GPU vertex buffer for this skinned mesh, for the previous frame.

During motion vector rendering (used for motion blur, temporal anti-aliasing, or other effects), skinned meshes that have [skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md) on alternate between two GPU vertex buffers. You can access the GPU vertex buffer for the current frame using [GetVertexBuffer](SkinnedMeshRenderer.GetVertexBuffer.md), and for the previous frame using `GetPreviousVertexBuffer`.  
  
You can use this method to access the skinned mesh vertex buffer for the previous frame in a [ComputeShader](ComputeShader.md). To do that, first request an appropriate buffer binding target via [vertexBufferTarget](SkinnedMeshRenderer-vertexBufferTarget.md), then get the graphics buffer using `GetPreviousVertexBuffer`, and then set it up as a parameter for your shaders using ComputeBuffer.SetBuffer, [Material.SetBuffer](Material.SetBuffer.md) and similar methods.  
  
Additional resources: [vertexBufferTarget](SkinnedMeshRenderer-vertexBufferTarget.md), [GetVertexBuffer](SkinnedMeshRenderer.GetVertexBuffer.md).
