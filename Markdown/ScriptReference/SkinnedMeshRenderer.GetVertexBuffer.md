---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.GetVertexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.GetVertexBuffer.html"
source_sha256: 9ff1801c3e5d15d79e7520fc4ba0414cfffad31576e65fc209ef61641759cc6c
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).GetVertexBuffer

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer GetVertexBuffer();
```

### Returns

**GraphicsBuffer**
The skinned mesh vertex buffer as a [GraphicsBuffer](GraphicsBuffer.md).

### Description

Retrieves a [GraphicsBuffer](GraphicsBuffer.md) that provides direct access to the GPU vertex buffer for this skinned mesh, for the current frame.

During motion vector rendering (used for motion blur, temporal anti-aliasing, or other effects), skinned meshes that have [skinnedMotionVectors](SkinnedMeshRenderer-skinnedMotionVectors.md) on alternate between two GPU vertex buffers. You can access the GPU vertex buffer for the current frame using `GetVertexBuffer`, and for the previous frame using [GetPreviousVertexBuffer](SkinnedMeshRenderer.GetPreviousVertexBuffer.md).  
  
You can use this method to access the skinned mesh vertex buffer for the current frame in a [ComputeShader](ComputeShader.md). To do that, first request an appropriate buffer binding target via [vertexBufferTarget](SkinnedMeshRenderer-vertexBufferTarget.md), then get the graphics buffer using `GetVertexBuffer`, and then set it up as a parameter for your shaders using ComputeBuffer.SetBuffer, [Material.SetBuffer](Material.SetBuffer.md) and similar methods.  
  
Additional resources: [vertexBufferTarget](SkinnedMeshRenderer-vertexBufferTarget.md), [GetPreviousVertexBuffer](SkinnedMeshRenderer.GetPreviousVertexBuffer.md).
