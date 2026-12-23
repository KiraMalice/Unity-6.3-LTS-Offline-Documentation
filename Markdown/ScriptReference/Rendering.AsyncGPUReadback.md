---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadback.html"
source_sha256: 45c3fa89fcc747d712ae5f6a8a5e81829bbb8757b36f5fdb9941d30965ce55b0
---

# AsyncGPUReadback

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Allows the asynchronous read back of GPU resources.

This class is used to copy resource data from the GPU to the CPU without any stall (GPU or CPU), but adds a few frames of latency.
Additional resources: [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md).  
  
Additional resources: [SystemInfo.supportsAsyncGPUReadback](SystemInfo-supportsAsyncGPUReadback.md), [SystemInfo.supportsAsyncGPUReadback](Device.SystemInfo-supportsAsyncGPUReadback.md).

### Static Methods

| Method | Description |
| --- | --- |
| [Request](Rendering.AsyncGPUReadback.Request.md) | Retrieves data asynchronously from a GPU resource. |
| [RequestAsync](Rendering.AsyncGPUReadback.RequestAsync.md) | Retrieves data asynchronously from a GPU resource. |
| [RequestIntoNativeArray](Rendering.AsyncGPUReadback.RequestIntoNativeArray.md) | Retrieves data asynchronously from a GPU Texture resource. |
| [RequestIntoNativeArrayAsync](Rendering.AsyncGPUReadback.RequestIntoNativeArrayAsync.md) | Retrieves data asynchronously from a GPU Texture resource. |
| [RequestIntoNativeSlice](Rendering.AsyncGPUReadback.RequestIntoNativeSlice.md) | Retrieves data asynchronously from a GPU Texture resource. |
| [RequestIntoNativeSliceAsync](Rendering.AsyncGPUReadback.RequestIntoNativeSliceAsync.md) | Retrieves data asynchronously from a GPU Texture resource. |
| [WaitAllRequests](Rendering.AsyncGPUReadback.WaitAllRequests.md) | Waits until the completion of every request. |
