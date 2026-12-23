---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.WaitOnGPUFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.WaitOnGPUFence.html"
source_sha256: 1ed4f1cb5b25d15390311e5cde3e688b3d7e7082e8fb3dd0bcdabbcde2c66bbd
---

**Method group is Obsolete**

# [CommandBuffer](Rendering.CommandBuffer.md).WaitOnGPUFence

## Declaration

```csharp
Obsolete 


public void WaitOnGPUFence(GPUFence fence,
Rendering.SynchronisationStage stage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fence | The GPUFence that the GPU will be instructed to wait upon. |
| stage | On some platforms there is a significant gap between the vertex processing completing and the pixel processing completing for a given draw call. This parameter allows for requested wait to be before the next items vertex or pixel processing begins. Some platforms can not differentiate between the start of vertex and pixel processing, these platforms will wait before the next items vertex processing. If a compute shader dispatch is the next item to be submitted then this parameter is ignored. |

### Description

This functionality is deprecated, and should no longer be used. Please use [CommandBuffer.WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md).
