---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.Initialize.html"
source_sha256: 5ac9e9393fb8115e3154a77951e52718efd85d718b7c8d8ba9328279a0278634
---

# [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md).Initialize

## Declaration

```csharp
public bool Initialize(LightTransport.IDeviceContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |

### Returns

**bool**
True if the initialization was successful.

### Description

Initialize the [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md).

Must be called before using the other methods provided by the interface. When initializing the [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md), the compute kernels are compiled.
