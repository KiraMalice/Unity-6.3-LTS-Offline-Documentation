---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.ExecuteCommandBufferAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.ExecuteCommandBufferAsync.html"
source_sha256: c89f0eda2cacc94fa321ae1aa666fafa10dff60725625b3593405500dac942f1
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).ExecuteCommandBufferAsync

## Declaration

```csharp
public void ExecuteCommandBufferAsync(Rendering.CommandBuffer commandBuffer,
Rendering.ComputeQueueType queueType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commandBuffer | The [CommandBuffer](Rendering.CommandBuffer.md) to be executed. |
| queueType | Describes the desired async compute queue the supplied [CommandBuffer](Rendering.CommandBuffer.md) should be executed on. |

### Description

Schedules the execution of a Command Buffer on an async compute queue. The [ComputeQueueType](Rendering.ComputeQueueType.md) that you pass in determines the queue order.

Note that all of the commands within the Command Buffer need to be of a type suitable for execution on the async compute queues. If the buffer contains any commands that are not appropriate then Unity logs an error and displays it in the Editor console window. The commands that a [CommandBuffer](Rendering.CommandBuffer.md) can use on async compute queues are:

- [CommandBuffer.BeginSample](Rendering.CommandBuffer.BeginSample.md)
- [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md)
- [CommandBuffer.CopyCounterValue](Rendering.CommandBuffer.CopyCounterValue.md)
- [CommandBuffer.CopyTexture](Rendering.CommandBuffer.CopyTexture.md)
- [CommandBuffer.CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md)
- [CommandBuffer.DisableShaderKeyword](Rendering.CommandBuffer.DisableShaderKeyword.md)
- [CommandBuffer.DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md)
- [CommandBuffer.EnableShaderKeyword](Rendering.CommandBuffer.EnableShaderKeyword.md)
- [CommandBuffer.EndSample](Rendering.CommandBuffer.EndSample.md)
- [CommandBuffer.GetTemporaryRT](Rendering.CommandBuffer.GetTemporaryRT.md)
- [CommandBuffer.GetTemporaryRTArray](Rendering.CommandBuffer.GetTemporaryRTArray.md)
- [CommandBuffer.IssuePluginEvent](Rendering.CommandBuffer.IssuePluginEvent.md)
- [CommandBuffer.ReleaseTemporaryRT](Rendering.CommandBuffer.ReleaseTemporaryRT.md)
- CommandBuffer.SetComputeBufferData
- [CommandBuffer.SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md)
- [CommandBuffer.SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md)
- [CommandBuffer.SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md)
- [CommandBuffer.SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md)
- [CommandBuffer.SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md)
- [CommandBuffer.SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md)
- [CommandBuffer.SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md)
- [CommandBuffer.SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md)
- [CommandBuffer.SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md)
- [CommandBuffer.SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md)
- [CommandBuffer.SetGlobalBuffer](Rendering.CommandBuffer.SetGlobalBuffer.md)
- [CommandBuffer.SetGlobalColor](Rendering.CommandBuffer.SetGlobalColor.md)
- [CommandBuffer.SetGlobalFloat](Rendering.CommandBuffer.SetGlobalFloat.md)
- [CommandBuffer.SetGlobalFloatArray](Rendering.CommandBuffer.SetGlobalFloatArray.md)
- [CommandBuffer.SetGlobalInt](Rendering.CommandBuffer.SetGlobalInt.md)
- [CommandBuffer.SetGlobalMatrix](Rendering.CommandBuffer.SetGlobalMatrix.md)
- [CommandBuffer.SetGlobalMatrixArray](Rendering.CommandBuffer.SetGlobalMatrixArray.md)
- [CommandBuffer.SetGlobalTexture](Rendering.CommandBuffer.SetGlobalTexture.md)
- [CommandBuffer.SetGlobalVector](Rendering.CommandBuffer.SetGlobalVector.md)
- [CommandBuffer.SetGlobalVectorArray](Rendering.CommandBuffer.SetGlobalVectorArray.md)
- CommandBuffer.WaitOnGraphicsFence

These commands are guaranteed to be executed on the same queue. If the target platform does not support async compute queues then Unity dispatches the work on the graphics queue.  
  
Additional resources: [SystemInfo.supportsAsyncCompute](SystemInfo-supportsAsyncCompute.md), GPUFence, [CommandBuffer](Rendering.CommandBuffer.md).
