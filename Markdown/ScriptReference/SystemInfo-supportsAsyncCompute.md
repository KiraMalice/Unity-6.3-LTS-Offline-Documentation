---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsAsyncCompute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsAsyncCompute.html"
source_sha256: f7b65913bb81a244f3d665b48853547a6d3948de6b9a85fb39ed6785cd03a671
---

# [SystemInfo](SystemInfo.md).supportsAsyncCompute

## Declaration

```csharp
public static bool supportsAsyncCompute;
```

### Description

Returns true when the platform supports asynchronous compute queues and false if otherwise.

Async compute queues let Unity submit compute shader work separately from graphics work, so the GPU can run both at the same time. This property is true only where the graphics API exposes async compute queues and Unity implements support for them.  
  
Unity implements async compute for DirectX 12. Platforms that use DirectX 11, Vulkan, Metal, OpenGL ES, or WebGPU return false. For information about support on console platforms, refer to the platform-specific documentation.  
  
Support depends on both the graphics API and the platform, and it changes between Unity versions. Query this property at runtime rather than assuming a fixed set of platforms.  
  
When this property is true, use [Graphics.ExecuteCommandBufferAsync](Graphics.ExecuteCommandBufferAsync.md) to submit a [CommandBuffer](Rendering.CommandBuffer.md) that dispatches a [ComputeShader](ComputeShader.md) on an async queue. In a custom render pipeline, use [ScriptableRenderContext.ExecuteCommandBufferAsync](Rendering.ScriptableRenderContext.ExecuteCommandBufferAsync.md) instead. Pass data to that work with a [ComputeBuffer](ComputeBuffer.md).
