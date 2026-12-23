---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.html"
source_sha256: 64dbd0edb63549bb3fe27a3393d33e5bb36050a03c8cbadf0946762b341f4d37
---

# ScriptableRenderContext

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Defines state and drawing commands that custom render pipelines use.

When you define a custom [RenderPipeline](Rendering.RenderPipeline.md), you use a ScriptableRenderContext to schedule and submit state updates and drawing commands to the GPU.  
  
A [RenderPipeline.Render](Rendering.RenderPipeline.Render.md) method implementation typically culls objects that the render pipeline doesn't need to render for every Camera (see [CullingResults](Rendering.CullingResults.md)), and then makes a series of calls to ScriptableRenderContext.DrawRenderers intermixed with [ScriptableRenderContext.ExecuteCommandBuffer](Rendering.ScriptableRenderContext.ExecuteCommandBuffer.md) calls. These calls set up global Shader properties, change render targets, dispatch compute shaders, and other rendering tasks. To actually execute the render loop, call [ScriptableRenderContext.Submit](Rendering.ScriptableRenderContext.Submit.md).  
  
Additional resources: [RenderPipeline](Rendering.RenderPipeline.md).

### Public Methods

| Method | Description |
| --- | --- |
| [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md) | Schedules the beginning of a new render pass. Only one render pass can be active at any time. |
| [BeginScopedRenderPass](Rendering.ScriptableRenderContext.BeginScopedRenderPass.md) | Schedules the beginning of a new render pass. If you call this a using-statement, Unity calls EndRenderPass automatically when exiting the using-block. Only one render pass can be active at any time. |
| [BeginScopedSubPass](Rendering.ScriptableRenderContext.BeginScopedSubPass.md) | Schedules the beginning of a new sub pass within a render pass. If you call this in a using-statement, Unity executes EndSubPass automatically when exiting the using-block. Render passes can never be standalone, they must always contain at least one sub pass. Only one sub pass can be active at any time. |
| [BeginSubPass](Rendering.ScriptableRenderContext.BeginSubPass.md) | Schedules the beginning of a new sub pass within a render pass. Render passes can never be standalone, they must always contain at least one sub pass. Only one sub pass can be active at any time. |
| [CreateGizmoRendererList](Rendering.ScriptableRenderContext.CreateGizmoRendererList.md) | Creates a new Gizmo RendererList. |
| [CreateRendererList](Rendering.ScriptableRenderContext.CreateRendererList.md) | Creates a new renderers RendererList. |
| [CreateShadowRendererList](Rendering.ScriptableRenderContext.CreateShadowRendererList.md) | Creates a new shadow RendererList. |
| [CreateSkyboxRendererList](Rendering.ScriptableRenderContext.CreateSkyboxRendererList.md) | Creates a new skybox RendererList. |
| [CreateUIOverlayRendererList](Rendering.ScriptableRenderContext.CreateUIOverlayRendererList.md) | Creates a new UIOverlay RendererList. |
| [CreateWireOverlayRendererList](Rendering.ScriptableRenderContext.CreateWireOverlayRendererList.md) | Creates a new WireOverlay RendererList. |
| [Cull](Rendering.ScriptableRenderContext.Cull.md) | Performs culling based on the ScriptableCullingParameters typically obtained from the Camera currently being rendered. |
| [CullShadowCasters](Rendering.ScriptableRenderContext.CullShadowCasters.md) | Performs shadow casters culling for all the visible lights. |
| [DrawGizmos](Rendering.ScriptableRenderContext.DrawGizmos.md) | Schedules the drawing of a subset of Gizmos (before or after post-processing) for the given Camera. |
| [DrawUIOverlay](Rendering.ScriptableRenderContext.DrawUIOverlay.md) | Draw the UI overlay. |
| [DrawWireOverlay](Rendering.ScriptableRenderContext.DrawWireOverlay.md) | Schedules the drawing of a wireframe overlay for a given Scene view Camera. |
| [EndRenderPass](Rendering.ScriptableRenderContext.EndRenderPass.md) | Schedules the end of a currently active render pass. |
| [EndSubPass](Rendering.ScriptableRenderContext.EndSubPass.md) | Schedules the end of the currently active sub pass. |
| [ExecuteCommandBuffer](Rendering.ScriptableRenderContext.ExecuteCommandBuffer.md) | Schedules the execution of a custom graphics Command Buffer. |
| [ExecuteCommandBufferAsync](Rendering.ScriptableRenderContext.ExecuteCommandBufferAsync.md) | Schedules the execution of a Command Buffer on an async compute queue. The ComputeQueueType that you pass in determines the queue order. |
| [HasInvokeOnRenderObjectCallbacks](Rendering.ScriptableRenderContext.HasInvokeOnRenderObjectCallbacks.md) | Check if any objects in the scene have OnRenderObject callbacks registered. |
| [InvokeOnRenderObjectCallback](Rendering.ScriptableRenderContext.InvokeOnRenderObjectCallback.md) | Schedules an invocation of the OnRenderObject callback for MonoBehaviour scripts. |
| [PrepareRendererListsAsync](Rendering.ScriptableRenderContext.PrepareRendererListsAsync.md) | Starts to process the provided RendererLists in the background. |
| [QueryRendererListStatus](Rendering.ScriptableRenderContext.QueryRendererListStatus.md) | Queries the status of a RendererList. |
| [SetupCameraProperties](Rendering.ScriptableRenderContext.SetupCameraProperties.md) | Schedules the setup of Camera specific global Shader variables. |
| [StartMultiEye](Rendering.ScriptableRenderContext.StartMultiEye.md) | Schedules a fine-grained beginning of stereo rendering on the ScriptableRenderContext. |
| [StereoEndRender](Rendering.ScriptableRenderContext.StereoEndRender.md) | Schedule notification of completion of stereo rendering on a single frame. |
| [StopMultiEye](Rendering.ScriptableRenderContext.StopMultiEye.md) | Schedules a stop of stereo rendering on the ScriptableRenderContext. |
| [Submit](Rendering.ScriptableRenderContext.Submit.md) | Submits all the scheduled commands to the rendering loop for execution. |
| [SubmitForRenderPassValidation](Rendering.ScriptableRenderContext.SubmitForRenderPassValidation.md) | This method submits all the scheduled commands to the rendering loop for validation. The validation checks whether render passes that were started with the BeginRenderPass call can execute the scheduled commands. |

### Static Methods

| Method | Description |
| --- | --- |
| [EmitGeometryForCamera](Rendering.ScriptableRenderContext.EmitGeometryForCamera.md) | Emits UI geometry for rendering for the specified camera. |
| [EmitWorldGeometryForSceneView](Rendering.ScriptableRenderContext.EmitWorldGeometryForSceneView.md) | Emits UI geometry into the Scene view for rendering. |
| [PopDisableApiRenderers](Rendering.ScriptableRenderContext.PopDisableApiRenderers.md) | Enable the immediate addition and removal of renderer scene nodes to the scene arrays. |
| [PushDisableApiRenderers](Rendering.ScriptableRenderContext.PushDisableApiRenderers.md) | Prevent the immediate addition or removal of renderer scene nodes to the scene arrays. This protects against the creation of invalid indices or dangling pointers caused by changes to the scene arrays after the culling output has been computed. |
