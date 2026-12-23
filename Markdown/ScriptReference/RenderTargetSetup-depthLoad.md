---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTargetSetup-depthLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTargetSetup-depthLoad.html"
source_sha256: bd9556fba8d3656ee2fb2d7899ac6f594bf43ffba4964a09ef51aa4b97249948
---

# [RenderTargetSetup](RenderTargetSetup.md).depthLoad

## Declaration

```csharp
public Rendering.RenderBufferLoadAction depthLoad;
```

### Description

Load Action for Depth Buffer. It will override any actions set on RenderBuffer itself.

Please note that not all platforms have load/store actions, so this setting might be ignored at runtime. Generally mobile-oriented graphics APIs (OpenGL ES, Metal) take advantage of these settings.
