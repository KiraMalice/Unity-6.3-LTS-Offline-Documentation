---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager.html"
source_sha256: 3663354b825a2ca6a19dbd012215d79a33023f1963f29c3c9536ac242bbb911f
---

# VFXManager

class in
UnityEngine.VFX

## Declaration

```csharp

```

### Description

Use this class to set a number of properties that control VisualEffect behavior within your Unity Project.

### Static Properties

| Property | Description |
| --- | --- |
| [fixedTimeStep](VFX.VFXManager-fixedTimeStep.md) | The fixed interval in which the frame rate updates. The tick rate is in seconds. |
| [maxDeltaTime](VFX.VFXManager-maxDeltaTime.md) | The maximum allowed delta time for an update interval. This limit affects fixedDeltaTime and deltaTime. The tick rate is in seconds. |

### Static Methods

| Method | Description |
| --- | --- |
| [FlushEmptyBatches](VFX.VFXManager.FlushEmptyBatches.md) | Deallocates all empty batches used in the VFX runtime. |
| [GetBatchedEffectInfo](VFX.VFXManager.GetBatchedEffectInfo.md) | Gets information on how a Visual Effect Asset is batched. |
| [GetBatchedEffectInfos](VFX.VFXManager.GetBatchedEffectInfos.md) | Gets batch information of all active Visual Effect Assets. |
| [IsCameraBufferNeeded](VFX.VFXManager.IsCameraBufferNeeded.md) | Queries which buffers the VFX Manager needs for the given Camera. |
| [PrepareCamera](VFX.VFXManager.PrepareCamera.md) | Use this method to prepare per-Camera VFX commands for this frame. |
| [ProcessCameraCommand](VFX.VFXManager.ProcessCameraCommand.md) | Use this method to process per-Camera VFX commands for the current frame. |
| [RequestRtasAabbConstruction](VFX.VFXManager.RequestRtasAabbConstruction.md) | Request the construction of AABB buffers by the Visual Effects for the current frame. |
| [SetCameraBuffer](VFX.VFXManager.SetCameraBuffer.md) | Use this method to set the buffer of a given type for this Camera. This allows the VFX Manager to use the buffer. |
| [SetRayTracingEnabled](VFX.VFXManager.SetRayTracingEnabled.md) | Enables or disables Ray Tracing for all Visual Effects. |
