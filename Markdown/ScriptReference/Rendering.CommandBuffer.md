---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.html"
source_sha256: e5b18a2a74ef42a9b135651a9f7c5446918fa46bf199e68bb531729a6cd9744d
---

# CommandBuffer

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

List of graphics commands to execute.

Command buffers hold list of rendering commands ("set render target, draw mesh, ..."). They can be set to execute at various points during camera rendering (see [Camera.AddCommandBuffer](Camera.AddCommandBuffer.md)), light rendering (see [Light.AddCommandBuffer](Light.AddCommandBuffer.md)) or be executed immediately (see [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md)).  
  
Typically they would be used to extend Unity's render pipelines in a custom way. For example, you could render some additional objects into deferred rendering G-buffer after all regular objects are done, or do custom processing of light
shadow maps. See [command buffers overview](../Manual/GraphicsCommandBuffers.md) page for more details.  
  
Command buffers can be created and then executed many times if needed.  
  
Additional resources: [Camera.AddCommandBuffer](Camera.AddCommandBuffer.md), [Light.AddCommandBuffer](Light.AddCommandBuffer.md), [CameraEvent](Rendering.CameraEvent.md), [LightEvent](Rendering.LightEvent.md), [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md), [command buffers overview](../Manual/GraphicsCommandBuffers.md).

### Static Properties

| Property | Description |
| --- | --- |
| [ThrowOnSetRenderTarget](Rendering.CommandBuffer.ThrowOnSetRenderTarget.md) | Throw an exception when SetRenderTarget is recorded on a command buffer. This is mainly usefull when using native renderpasses to avoid inadvertently recording SetRenderTarget commands on the command buffer. |

### Properties

| Property | Description |
| --- | --- |
| [name](Rendering.CommandBuffer-name.md) | Name of this command buffer. |
| [sizeInBytes](Rendering.CommandBuffer-sizeInBytes.md) | Size of this command buffer in bytes (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [CommandBuffer](Rendering.CommandBuffer-ctor.md) | Create a new empty command buffer. |

### Public Methods

| Method | Description |
| --- | --- |
| [BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md) | Begin a new native render pass. |
| [BeginSample](Rendering.CommandBuffer.BeginSample.md) | Adds a command to begin profile sampling. |
| [Blit](Rendering.CommandBuffer.Blit.md) | Adds a command to use a shader to copy the pixel data from a texture into a render texture. |
| [BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md) | Adds a command to build the RayTracingAccelerationStructure to be used in a ray tracing dispatch or when using inline ray tracing (ray queries). |
| [Clear](Rendering.CommandBuffer.Clear.md) | Clear all commands in the buffer. |
| [ClearRandomWriteTargets](Rendering.CommandBuffer.ClearRandomWriteTargets.md) | Unset random write targets for Shader Model 4.5 level pixel shaders. |
| [ClearRenderTarget](Rendering.CommandBuffer.ClearRenderTarget.md) | Adds a "clear render target" command. |
| [ConfigureFoveatedRendering](Rendering.CommandBuffer.ConfigureFoveatedRendering.md) | Adds a command to configure foveated rendering. |
| [ConvertTexture](Rendering.CommandBuffer.ConvertTexture.md) | Adds a command to copy the pixel data from one texture, convert the data into a different format, and copy it into another texture. |
| [CopyBuffer](Rendering.CommandBuffer.CopyBuffer.md) | Adds a command to copy the contents of one GraphicsBuffer into another. |
| [CopyCounterValue](Rendering.CommandBuffer.CopyCounterValue.md) | Adds a command to copy ComputeBuffer or GraphicsBuffer counter value. |
| [CopyTexture](Rendering.CommandBuffer.CopyTexture.md) | Adds a command to copy pixel data from one texture to another. |
| [CreateAsyncGraphicsFence](Rendering.CommandBuffer.CreateAsyncGraphicsFence.md) | Shortcut for calling CommandBuffer.CreateGraphicsFence with GraphicsFenceType.AsyncQueueSynchronisation as the first parameter. |
| [CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md) | Creates a GraphicsFence. |
| [DisableKeyword](Rendering.CommandBuffer.DisableKeyword.md) | Adds a command to disable a global or local shader keyword. |
| [DisableScissorRect](Rendering.CommandBuffer.DisableScissorRect.md) | Add a command to disable the hardware scissor rectangle. |
| [DisableShaderKeyword](Rendering.CommandBuffer.DisableShaderKeyword.md) | Adds a command to disable a global shader keyword with a given name. |
| [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md) | Add a command to execute a ComputeShader. |
| [DispatchRays](Rendering.CommandBuffer.DispatchRays.md) | Adds a command to execute a RayTracingShader. |
| [DrawMesh](Rendering.CommandBuffer.DrawMesh.md) | Add a "draw mesh" command. |
| [DrawMeshInstanced](Rendering.CommandBuffer.DrawMeshInstanced.md) | Adds a "draw mesh with instancing" command.The mesh will be just drawn once, it won't be per-pixel lit and will not cast or receive realtime shadows.The command will not immediately fail and throw an exception if Material.enableInstancing is false, but it will log an error and skips rendering each time the command is being executed if such a condition is detected.InvalidOperationException will be thrown if the current platform doesn't support this API (i.e. if GPU instancing is not available). See SystemInfo.supportsInstancing. |
| [DrawMeshInstancedIndirect](Rendering.CommandBuffer.DrawMeshInstancedIndirect.md) | Add a "draw mesh with indirect instancing" command. |
| [DrawMeshInstancedProcedural](Rendering.CommandBuffer.DrawMeshInstancedProcedural.md) | Add a "draw mesh with instancing" command.Draw a mesh using Procedural Instancing. This is similar to Graphics.DrawMeshInstancedIndirect, except that when the instance count is known from script, it can be supplied directly using this method, rather than via a ComputeBuffer. If Material.enableInstancing is false, the command logs an error and skips rendering each time the command is executed; the command does not immediately fail and throw an exception.InvalidOperationException will be thrown if the current platform doesn't support this API (for example, if GPU instancing is not available). See SystemInfo.supportsInstancing. |
| [DrawOcclusionMesh](Rendering.CommandBuffer.DrawOcclusionMesh.md) | Adds a command onto the commandbuffer to draw the VR Device's occlusion mesh to the current render target. |
| [DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md) | Add a "draw procedural geometry" command. |
| [DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md) | Add a "draw procedural geometry" command. |
| [DrawRenderer](Rendering.CommandBuffer.DrawRenderer.md) | Add a "draw renderer" command. |
| [DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) | Adds a "draw renderer list" command. |
| [EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md) | Adds a command to enable a global or local shader keyword. |
| [EnableScissorRect](Rendering.CommandBuffer.EnableScissorRect.md) | Add a command to enable the hardware scissor rectangle. |
| [EnableShaderKeyword](Rendering.CommandBuffer.EnableShaderKeyword.md) | Adds a command to enable a global keyword with a given name. |
| [EndRenderPass](Rendering.CommandBuffer.EndRenderPass.md) | Terminate the active native renderpass. |
| [EndSample](Rendering.CommandBuffer.EndSample.md) | Adds a command to end profile sampling. |
| [GenerateMips](Rendering.CommandBuffer.GenerateMips.md) | Generate mipmap levels of a render texture. |
| [GetTemporaryRT](Rendering.CommandBuffer.GetTemporaryRT.md) | Add a "get a temporary render texture" command. |
| [GetTemporaryRTArray](Rendering.CommandBuffer.GetTemporaryRTArray.md) | Add a "get a temporary render texture array" command. |
| [IncrementUpdateCount](Rendering.CommandBuffer.IncrementUpdateCount.md) | Increments the updateCount property of a Texture. |
| [InvokeOnRenderObjectCallbacks](Rendering.CommandBuffer.InvokeOnRenderObjectCallbacks.md) | Schedules an invocation of the OnRenderObject callback for MonoBehaviour scripts. |
| [IssuePluginCustomBlit](Rendering.CommandBuffer.IssuePluginCustomBlit.md) | Send a user-defined blit event to a native code plugin. |
| [IssuePluginCustomTextureUpdateV2](Rendering.CommandBuffer.IssuePluginCustomTextureUpdateV2.md) | Send a texture update event to a native code plugin. |
| [IssuePluginEvent](Rendering.CommandBuffer.IssuePluginEvent.md) | Send a user-defined event to a native code plugin. |
| [IssuePluginEventAndData](Rendering.CommandBuffer.IssuePluginEventAndData.md) | Send a user-defined event to a native code plugin with custom data. |
| [IssuePluginEventAndDataWithFlags](Rendering.CommandBuffer.IssuePluginEventAndDataWithFlags.md) | Send a user-defined event to a native code plugin with custom data and callback flags. |
| [MarkLateLatchMatrixShaderPropertyID](Rendering.CommandBuffer.MarkLateLatchMatrixShaderPropertyID.md) | Mark a global shader property id to be late latched. Possible shader properties include view, inverseView, viewProjection, and inverseViewProjection matrices. The Universal Render Pipeline (URP) uses this function to support late latching of shader properties. If you call this function when using built-in Unity rendering or the High-Definition Rendering Pipeline (HDRP), the results are ignored. |
| [NextSubPass](Rendering.CommandBuffer.NextSubPass.md) | Start the next native subpass as discribed by CommandBuffer.BeginRenderPass. |
| [ReleaseTemporaryRT](Rendering.CommandBuffer.ReleaseTemporaryRT.md) | Add a "release a temporary render texture" command. |
| [RequestAsyncReadback](Rendering.CommandBuffer.RequestAsyncReadback.md) | Adds an asynchonous GPU readback request command to the command buffer. |
| [RequestAsyncReadbackIntoNativeArray](Rendering.CommandBuffer.RequestAsyncReadbackIntoNativeArray.md) | Adds an asynchonous GPU readback request command to the command buffer. |
| [RequestAsyncReadbackIntoNativeSlice](Rendering.CommandBuffer.RequestAsyncReadbackIntoNativeSlice.md) | Adds an asynchonous GPU readback request command to the command buffer. |
| [ResetShadingRate](Rendering.CommandBuffer.ResetShadingRate.md) | Add a "reset all shading rate states and images to their defaults" command. |
| [ResolveAntiAliasedSurface](Rendering.CommandBuffer.ResolveAntiAliasedSurface.md) | Force an antialiased render texture to be resolved. |
| [SetBufferCounterValue](Rendering.CommandBuffer.SetBufferCounterValue.md) | Adds a command to set the counter value of append/consume buffer. |
| [SetBufferData](Rendering.CommandBuffer.SetBufferData.md) | Adds a command to set the buffer with values from an array. |
| [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md) | Adds a command to set an input or output buffer parameter on a ComputeShader. |
| [SetComputeConstantBufferParam](Rendering.CommandBuffer.SetComputeConstantBufferParam.md) | Adds a command to set a constant buffer on a ComputeShader. |
| [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md) | Adds a command to set a float parameter on a ComputeShader. |
| [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md) | Adds a command to set multiple consecutive float parameters on a ComputeShader. |
| [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md) | Adds a command to set an integer parameter on a ComputeShader. |
| [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md) | Adds a command to set multiple consecutive integer parameters on a ComputeShader. |
| [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md) | Adds a command to set a matrix array parameter on a ComputeShader. |
| [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md) | Adds a command to set a matrix parameter on a ComputeShader. |
| [SetComputeParamsFromMaterial](Rendering.CommandBuffer.SetComputeParamsFromMaterial.md) | Sets the parameters for a compute shader kernel from a Material. |
| [SetComputeTextureParam](Rendering.CommandBuffer.SetComputeTextureParam.md) | Adds a command to set a texture parameter on a ComputeShader. |
| [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md) | Adds a command to set a vector array parameter on a ComputeShader. |
| [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md) | Adds a command to set a vector parameter on a ComputeShader. |
| [SetExecutionFlags](Rendering.CommandBuffer.SetExecutionFlags.md) | Set flags describing the intention for how the command buffer will be executed. |
| [SetFoveatedRenderingMode](Rendering.CommandBuffer.SetFoveatedRenderingMode.md) | Adds a command to set the mode to use for foveated rendering. |
| [SetGlobalBuffer](Rendering.CommandBuffer.SetGlobalBuffer.md) | Add a "set global shader buffer property" command. |
| [SetGlobalColor](Rendering.CommandBuffer.SetGlobalColor.md) | Add a "set global shader color property" command. |
| [SetGlobalConstantBuffer](Rendering.CommandBuffer.SetGlobalConstantBuffer.md) | Add a command to bind a global constant buffer. |
| [SetGlobalDepthBias](Rendering.CommandBuffer.SetGlobalDepthBias.md) | Adds a command to set the global depth bias. |
| [SetGlobalFloat](Rendering.CommandBuffer.SetGlobalFloat.md) | Add a "set global shader float property" command. |
| [SetGlobalFloatArray](Rendering.CommandBuffer.SetGlobalFloatArray.md) | Add a "set global shader float array property" command. |
| [SetGlobalInt](Rendering.CommandBuffer.SetGlobalInt.md) | Adds a command to set the value of a given property for all Shaders, where the property has a type of Int in ShaderLab code. |
| [SetGlobalInteger](Rendering.CommandBuffer.SetGlobalInteger.md) | Adds a command to set the value of a given property for all Shaders, where the property is an integer. |
| [SetGlobalMatrix](Rendering.CommandBuffer.SetGlobalMatrix.md) | Add a "set global shader matrix property" command. |
| [SetGlobalMatrixArray](Rendering.CommandBuffer.SetGlobalMatrixArray.md) | Add a "set global shader matrix array property" command. |
| [SetGlobalRayTracingAccelerationStructure](Rendering.CommandBuffer.SetGlobalRayTracingAccelerationStructure.md) | Adds a command to bind the RayTracingAccelerationStructure object to all shader stages. |
| [SetGlobalTexture](Rendering.CommandBuffer.SetGlobalTexture.md) | Add a "set global shader texture property" command, referencing a RenderTexture. |
| [SetGlobalVector](Rendering.CommandBuffer.SetGlobalVector.md) | Add a "set global shader vector property" command. |
| [SetGlobalVectorArray](Rendering.CommandBuffer.SetGlobalVectorArray.md) | Add a "set global shader vector array property" command. |
| [SetInstanceMultiplier](Rendering.CommandBuffer.SetInstanceMultiplier.md) | Adds a command to multiply the instance count of every draw call by a specific multiplier. |
| [SetInvertCulling](Rendering.CommandBuffer.SetInvertCulling.md) | Add a "set invert culling" command to the buffer. |
| [SetKeyword](Rendering.CommandBuffer.SetKeyword.md) | Adds a command to set the state of a global or local shader keyword. |
| [SetLateLatchProjectionMatrices](Rendering.CommandBuffer.SetLateLatchProjectionMatrices.md) | Set the current stereo projection matrices for late latching. Stereo matrices is passed in as an array of two matrices. |
| [SetProjectionMatrix](Rendering.CommandBuffer.SetProjectionMatrix.md) | Add a command to set the projection matrix. |
| [SetRandomWriteTarget](Rendering.CommandBuffer.SetRandomWriteTarget.md) | Set random write target for Shader Model 4.5 level pixel shaders. |
| [SetRayTracingAccelerationStructure](Rendering.CommandBuffer.SetRayTracingAccelerationStructure.md) | Adds a command to set the RayTracingAccelerationStructure to be used in a RayTracingShader or a ComputeShader. |
| [SetRayTracingBufferParam](Rendering.CommandBuffer.SetRayTracingBufferParam.md) | Adds a command to set an input or output buffer parameter on a RayTracingShader. |
| [SetRayTracingConstantBufferParam](Rendering.CommandBuffer.SetRayTracingConstantBufferParam.md) | Adds a command to set a constant buffer on a RayTracingShader. |
| [SetRayTracingFloatParam](Rendering.CommandBuffer.SetRayTracingFloatParam.md) | Adds a command to set a float parameter on a RayTracingShader. |
| [SetRayTracingFloatParams](Rendering.CommandBuffer.SetRayTracingFloatParams.md) | Adds a command to set multiple consecutive float parameters on a RayTracingShader. |
| [SetRayTracingIntParam](Rendering.CommandBuffer.SetRayTracingIntParam.md) | Adds a command to set an integer parameter on a RayTracingShader. |
| [SetRayTracingIntParams](Rendering.CommandBuffer.SetRayTracingIntParams.md) | Adds a command to set multiple consecutive integer parameters on a RayTracingShader. |
| [SetRayTracingMatrixArrayParam](Rendering.CommandBuffer.SetRayTracingMatrixArrayParam.md) | Adds a command to set a matrix array parameter on a RayTracingShader. |
| [SetRayTracingMatrixParam](Rendering.CommandBuffer.SetRayTracingMatrixParam.md) | Adds a command to set a matrix parameter on a RayTracingShader. |
| [SetRayTracingShaderPass](Rendering.CommandBuffer.SetRayTracingShaderPass.md) | Adds a command to select which Shader Pass to use when executing ray/geometry intersection shaders. |
| [SetRayTracingTextureParam](Rendering.CommandBuffer.SetRayTracingTextureParam.md) | Adds a command to set a texture parameter on a RayTracingShader. |
| [SetRayTracingVectorArrayParam](Rendering.CommandBuffer.SetRayTracingVectorArrayParam.md) | Adds a command to set a vector array parameter on a RayTracingShader. |
| [SetRayTracingVectorParam](Rendering.CommandBuffer.SetRayTracingVectorParam.md) | Adds a command to set a vector parameter on a RayTracingShader. |
| [SetRenderTarget](Rendering.CommandBuffer.SetRenderTarget.md) | Add a "set active render target" command. |
| [SetShadingRateCombiner](Rendering.CommandBuffer.SetShadingRateCombiner.md) | Sets the shading rate combiner for a specific stage. |
| [SetShadingRateFragmentSize](Rendering.CommandBuffer.SetShadingRateFragmentSize.md) | Add a "set base shading rate" command. |
| [SetShadingRateImage](Rendering.CommandBuffer.SetShadingRateImage.md) | Add a "set shading rate image" command. |
| [SetShadowSamplingMode](Rendering.CommandBuffer.SetShadowSamplingMode.md) | Add a "set shadow sampling mode" command. |
| [SetSinglePassStereo](Rendering.CommandBuffer.SetSinglePassStereo.md) | Add a command to set single-pass stereo mode for the camera. |
| [SetupCameraProperties](Rendering.CommandBuffer.SetupCameraProperties.md) | Schedules the setup of Camera specific global Shader variables. |
| [SetViewMatrix](Rendering.CommandBuffer.SetViewMatrix.md) | Add a command to set the view matrix. |
| [SetViewport](Rendering.CommandBuffer.SetViewport.md) | Add a command to set the rendering viewport. |
| [SetViewProjectionMatrices](Rendering.CommandBuffer.SetViewProjectionMatrices.md) | Add a command to set the view and projection matrices. |
| [SetWireframe](Rendering.CommandBuffer.SetWireframe.md) | Add a "set wireframe" command to the buffer. |
| [UnmarkLateLatchMatrix](Rendering.CommandBuffer.UnmarkLateLatchMatrix.md) | Unmark a global shader property for late latching. After unmarking, the shader property will no longer be late latched. This function is intended for the Universal Render Pipeline (URP) to specify late latched shader properties. |
| [WaitAllAsyncReadbackRequests](Rendering.CommandBuffer.WaitAllAsyncReadbackRequests.md) | Adds an "AsyncGPUReadback.WaitAllRequests" command to the CommandBuffer. |
| [WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md) | Instructs the GPU to pause processing of the queue until it passes through the GraphicsFence fence. |
