---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRBlitParams-foveatedRenderingInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRBlitParams-foveatedRenderingInfo.html"
source_sha256: 903abd9f2a6743e067d5c21c434684ec53b1e80618939bdbd70b0cf0ef90f879
---

# [XRDisplaySubsystem.XRBlitParams](XR.XRDisplaySubsystem.XRBlitParams.md).foveatedRenderingInfo

## Declaration

```csharp
public IntPtr foveatedRenderingInfo;
```

### Description

A pointer to a native struct containing platform-specific data for foveated rendering.

This pointer can be passed to CommandBuffer.ConfigureFoveatRendering by the scriptable rendering pipeline implementation.
