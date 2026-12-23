---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTargetSetup-colorLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTargetSetup-colorLoad.html"
source_sha256: b53b08b826b8d5df0e0830bcf7366068f9f0a26be2182e55ab1413e3be44c1de
---

# [RenderTargetSetup](RenderTargetSetup.md).colorLoad

## Declaration

```csharp
public RenderBufferLoadAction[] colorLoad;
```

### Description

Load Actions for Color Buffers. It will override any actions set on RenderBuffers themselves.

Please note that not all platforms have load/store actions, so this setting might be ignored at runtime. Generally mobile-oriented graphics APIs (OpenGL ES, Metal) take advantage of these settings.
