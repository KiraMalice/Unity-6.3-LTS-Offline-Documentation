---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ComputeQueueType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ComputeQueueType.html"
source_sha256: b2fc35995d19482b0516ad53aeabf7f6da1d21dc370a8f4e13c8d515d589e1ba
---

# ComputeQueueType

enumeration

## Declaration

```csharp

```

### Description

Describes the desired characteristics with respect to prioritisation and load balancing of the queue that a command buffer being submitted via [Graphics.ExecuteCommandBufferAsync](Graphics.ExecuteCommandBufferAsync.md) or [[ScriptableRenderContext.ExecuteCommandBufferAsync] should be sent to.

### Properties

| Property | Description |
| --- | --- |
| [Default](Rendering.ComputeQueueType.Default.md) | This queue type would be the choice for compute tasks supporting or as optimisations to graphics processing. CommandBuffers sent to this queue would be expected to complete within the scope of a single frame and likely be synchronised with the graphics queue via GPUFences. Dispatches on default queue types would execute at a lower priority than graphics queue tasks. |
| [Background](Rendering.ComputeQueueType.Background.md) | Background queue types would be the choice for tasks intended to run for an extended period of time, e.g for most of a frame or for several frames. Dispatches on background queues would execute at a lower priority than gfx queue tasks. |
| [Urgent](Rendering.ComputeQueueType.Urgent.md) | This queue type would be the choice for compute tasks requiring processing as soon as possible and would be prioritised over the graphics queue. |
