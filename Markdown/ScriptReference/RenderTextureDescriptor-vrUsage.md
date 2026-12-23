---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-vrUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-vrUsage.html"
source_sha256: 8560988b52c1be9f8dc08daadcef72bfe226debdd6c8c1017c3c9b1219201cf8
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).vrUsage

## Declaration

```csharp
public VRTextureUsage vrUsage;
```

### Description

If this RenderTexture is a VR eye texture used in stereoscopic rendering, this property decides what special rendering occurs, if any. Instead of setting this manually, use the value returned by [eyeTextureDesc](XR.XRSettings-eyeTextureDesc.md) or other VR functions returning a [RenderTextureDescriptor](RenderTextureDescriptor.md).
