---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.AddCommandBufferAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.AddCommandBufferAsync.html"
source_sha256: a4600a088797ae47601060e5928c0ef97443991f35b9f33377d18db543d1b88d
---

# [Camera](Camera.md).AddCommandBufferAsync

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void AddCommandBufferAsync(Rendering.CameraEvent evt,
Rendering.CommandBuffer buffer,
Rendering.ComputeQueueType queueType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The point during the graphics processing at which this command buffer should commence on the GPU. |
| buffer | The buffer to execute. |
| queueType | The desired async compute queue type to execute the buffer on. |

### Description

Adds a command buffer to the GPU's async compute queues and executes that command buffer when graphics processing reaches a given point.

Executes an async compute command buffer on the GPU when the graphics queues processing reaches a point described by the evt parameter.  
  
Multiple command buffers can be set to execute at the same camera event (or even the same buffer can be added multiple times). To remove a command buffer from execution, use [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md).  
  
The command buffer can only call the following commands for execution on the async compute queues, otherwise an error will be logged and displayed in the Editor window:  
  
[CommandBuffer.BeginSample](Rendering.CommandBuffer.BeginSample.md)  
  
[CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md)  
  
[CommandBuffer.CopyCounterValue](Rendering.CommandBuffer.CopyCounterValue.md)  
  
[CommandBuffer.CopyTexture](Rendering.CommandBuffer.CopyTexture.md)  
  
CommandBuffer.CreateGPUFence  
  
[CommandBuffer.DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md)  
  
[CommandBuffer.EndSample](Rendering.CommandBuffer.EndSample.md)  
  
[CommandBuffer.IssuePluginEvent](Rendering.CommandBuffer.IssuePluginEvent.md)  
  
[CommandBuffer.SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md)  
  
[CommandBuffer.SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md)  
  
[CommandBuffer.SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md)  
  
[CommandBuffer.SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md)  
  
[CommandBuffer.SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md)  
  
CommandBuffer.WaitOnGPUFence  
  
All of the commands within the buffer are guaranteed to be executed on the same queue. If the target platform does not support async compute queues then the work is dispatched on the graphics queue.
This API is only available with the Built-in renderer.  
  
Additional resources:GPUFence, [SystemInfo.supportsAsyncCompute](SystemInfo-supportsAsyncCompute.md), [CommandBuffer](Rendering.CommandBuffer.md), [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md), [GetCommandBuffers](Camera.GetCommandBuffers.md).
