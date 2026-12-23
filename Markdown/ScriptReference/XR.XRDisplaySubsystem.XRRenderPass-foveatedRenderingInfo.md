---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-foveatedRenderingInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-foveatedRenderingInfo.html"
source_sha256: dc263fdbab3fae8b431d020308d95887d49ae97749047954da7ad64bd32dace6
---

# [XRDisplaySubsystem.XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md).foveatedRenderingInfo

## Declaration

```csharp
public IntPtr foveatedRenderingInfo;
```

### Description

A pointer to a native struct containing platform-specific data for foveated rendering.

This pointer can be passed to CommandBuffer.ConfigureFoveatRendering by the scriptable rendering pipeline implementation.
