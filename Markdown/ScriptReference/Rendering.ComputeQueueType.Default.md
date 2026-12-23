---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ComputeQueueType.Default.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ComputeQueueType.Default.html"
source_sha256: aee9b3635d8331f002df04ead68fd7e7d070af1f6adec72eb0317e6f24b57db0
---

# [ComputeQueueType](Rendering.ComputeQueueType.md).Default

## Declaration

```csharp

```

### Description

This queue type would be the choice for compute tasks supporting or as optimisations to graphics processing. CommandBuffers sent to this queue would be expected to complete within the scope of a single frame and likely be synchronised with the graphics queue via GPUFences. Dispatches on default queue types would execute at a lower priority than graphics queue tasks.
