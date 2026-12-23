---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.ExecuteCommandBufferAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.ExecuteCommandBufferAsync.html"
source_sha256: ec209a3281f27533a3336244c1481a8826611d2f89537020475306366e41b1ee
---

# [Graphics](Graphics.md).ExecuteCommandBufferAsync

## Declaration

```csharp
public static void ExecuteCommandBufferAsync(Rendering.CommandBuffer buffer,
Rendering.ComputeQueueType queueType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | The [CommandBuffer](Rendering.CommandBuffer.md) to be executed. |
| queueType | Describes the desired async compute queue the supplied [CommandBuffer](Rendering.CommandBuffer.md) should be executed on. |

### Description

Executes a command buffer on an async compute queue with the queue selected based on the [ComputeQueueType](Rendering.ComputeQueueType.md) parameter passed.

It is required that all of the commands within the command buffer be of a type suitable for execution on the async compute queues. If the buffer contains any commands that are not appropriate then an error will be logged and displayed in the editor window. Specifically the following commands are permitted in a [CommandBuffer](Rendering.CommandBuffer.md) intended for async execution:  
  
[CommandBuffer.BeginSample](Rendering.CommandBuffer.BeginSample.md)  
  
[CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md)  
  
[CommandBuffer.CopyCounterValue](Rendering.CommandBuffer.CopyCounterValue.md)  
  
[CommandBuffer.CopyTexture](Rendering.CommandBuffer.CopyTexture.md)  
  
[CommandBuffer.CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md)  
  
[CommandBuffer.DisableShaderKeyword](Rendering.CommandBuffer.DisableShaderKeyword.md)  
  
[CommandBuffer.DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md)  
  
[CommandBuffer.EnableShaderKeyword](Rendering.CommandBuffer.EnableShaderKeyword.md)  
  
[CommandBuffer.EndSample](Rendering.CommandBuffer.EndSample.md)  
  
[CommandBuffer.GetTemporaryRT](Rendering.CommandBuffer.GetTemporaryRT.md)  
  
[CommandBuffer.GetTemporaryRTArray](Rendering.CommandBuffer.GetTemporaryRTArray.md)  
  
[CommandBuffer.IssuePluginEvent](Rendering.CommandBuffer.IssuePluginEvent.md)  
  
[CommandBuffer.ReleaseTemporaryRT](Rendering.CommandBuffer.ReleaseTemporaryRT.md)  
  
CommandBuffer.SetComputeBufferData  
  
[CommandBuffer.SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md)  
  
[CommandBuffer.SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md)  
  
[CommandBuffer.SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md)  
  
[CommandBuffer.SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md)  
  
[CommandBuffer.SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md)  
  
[CommandBuffer.SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md)  
  
[CommandBuffer.SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md)  
  
[CommandBuffer.SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md)  
  
[CommandBuffer.SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md)  
  
[CommandBuffer.SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md)  
  
[CommandBuffer.SetGlobalBuffer](Rendering.CommandBuffer.SetGlobalBuffer.md)  
  
[CommandBuffer.SetGlobalColor](Rendering.CommandBuffer.SetGlobalColor.md)  
  
[CommandBuffer.SetGlobalFloat](Rendering.CommandBuffer.SetGlobalFloat.md)  
  
[CommandBuffer.SetGlobalFloatArray](Rendering.CommandBuffer.SetGlobalFloatArray.md)  
  
[CommandBuffer.SetGlobalInt](Rendering.CommandBuffer.SetGlobalInt.md)  
  
[CommandBuffer.SetGlobalMatrix](Rendering.CommandBuffer.SetGlobalMatrix.md)  
  
[CommandBuffer.SetGlobalMatrixArray](Rendering.CommandBuffer.SetGlobalMatrixArray.md)  
  
[CommandBuffer.SetGlobalTexture](Rendering.CommandBuffer.SetGlobalTexture.md)  
  
[CommandBuffer.SetGlobalVector](Rendering.CommandBuffer.SetGlobalVector.md)  
  
[CommandBuffer.SetGlobalVectorArray](Rendering.CommandBuffer.SetGlobalVectorArray.md)  
  
CommandBuffer.WaitOnGraphicsFence  
  
All of the commands within the buffer are guaranteed to be executed on the same queue. If the target platform does not support async compute queues then the work is dispatched on the graphics queue.

Additional resources: [SystemInfo.supportsAsyncCompute](SystemInfo-supportsAsyncCompute.md) , GPUFence, [CommandBuffer](Rendering.CommandBuffer.md).
