---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.DispatchIndirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.DispatchIndirect.html"
source_sha256: f4e5c8f38289ac814f862991168d28694407b02c7630657ef25a982f93313b11
---

# [RayTracingShader](Rendering.RayTracingShader.md).DispatchIndirect

## Declaration

```csharp
public void DispatchIndirect(string rayGenFunctionName,
GraphicsBuffer argsBuffer,
uint argsOffset,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayGenFunctionName | The name of the ray generation shader. |
| argsBuffer | Buffer containing dispatch dimensions. |
| argsOffset | The byte offset into the buffer where the dispatch dimensions start. |
| camera | If you pass this parameter, Unity sets up built-in shader variables related to that camera. |

### Description

Dispatches this [RayTracingShader](Rendering.RayTracingShader.md).

This method is similar to [Dispatch](Rendering.RayTracingShader.Dispatch.md) but the GPU retrieves the dispatch dimensions from `argsBuffer`. The typical use case is generating arbitrary amount of data using a [ComputeShader](ComputeShader.md) and then dispatching that data, without requiring a readback to the CPU to retrieve the data size.  
  
The buffer with arguments, `argsBuffer`, must contain three integer numbers at given `argsOffset` values representing the dispatch dimensions: width, height and depth.   
  
Additional resources: [SystemInfo.supportsIndirectDispatchRays](SystemInfo-supportsIndirectDispatchRays.md), [GraphicsBuffer.CopyCount](GraphicsBuffer.CopyCount.md).
