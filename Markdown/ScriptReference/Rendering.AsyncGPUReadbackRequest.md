---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadbackRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadbackRequest.html"
source_sha256: d85efa45ae19209de1612424fb590c1643f4db818c42f3918971c512c9633a70
---

# AsyncGPUReadbackRequest

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an asynchronous request for a GPU resource.

Use [AsyncGPUReadback.Request](Rendering.AsyncGPUReadback.Request.md) to retrieve an asynchronous request for a GPU resource.
Pending requests are automatically updated each frame. The result is accessible only for a single frame once is successfully fulfilled and this request is then disposed of in the following frame.
Common uses for this are to query [AsyncGPUReadbackRequest.done](Rendering.AsyncGPUReadbackRequest-done.md) each frame (or within a coroutine) and then call [AsyncGPUReadbackRequest.GetData](Rendering.AsyncGPUReadbackRequest.GetData.md) if the [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) is false.
You don't have to manage the request lifetime as this is managed internally. A request that has been disposed of will result in the [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) property being true.
Additional resources:[AsyncGPUReadback](Rendering.AsyncGPUReadback.md).

### Properties

| Property | Description |
| --- | --- |
| [depth](Rendering.AsyncGPUReadbackRequest-depth.md) | When reading data from a ComputeBuffer, depth is 1, otherwise, the property takes the value of the requested depth from the texture. |
| [done](Rendering.AsyncGPUReadbackRequest-done.md) | Checks whether the request has been processed. |
| [forcePlayerLoopUpdate](Rendering.AsyncGPUReadbackRequest-forcePlayerLoopUpdate.md) | In the Editor, defines whether the Player loop is updated while the GPU request is in flight. |
| [hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) | This property is true if the request has encountered an error. |
| [height](Rendering.AsyncGPUReadbackRequest-height.md) | When reading data from a ComputeBuffer, height is 1, otherwise, the property takes the value of the requested height from the texture. |
| [layerCount](Rendering.AsyncGPUReadbackRequest-layerCount.md) | Number of layers in the current request. |
| [layerDataSize](Rendering.AsyncGPUReadbackRequest-layerDataSize.md) | The size in bytes of one layer of the readback data. |
| [width](Rendering.AsyncGPUReadbackRequest-width.md) | The width of the requested GPU data. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetData](Rendering.AsyncGPUReadbackRequest.GetData.md) | Fetches the data of a successful request. |
| [Update](Rendering.AsyncGPUReadbackRequest.Update.md) | Triggers an update of the request. |
| [WaitForCompletion](Rendering.AsyncGPUReadbackRequest.WaitForCompletion.md) | Waits for completion of the request. |
