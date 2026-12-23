---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTargetSetup-depthStore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTargetSetup-depthStore.html"
source_sha256: 3c97f8d69326847b8aef483ad0a22b731a85a94c1811494ae43f715fe7875b83
---

# [RenderTargetSetup](RenderTargetSetup.md).depthStore

## Declaration

```csharp
public Rendering.RenderBufferStoreAction depthStore;
```

### Description

Store Actions for Depth Buffer. It will override any actions set on RenderBuffer itself.

Please note that not all platforms have load/store actions, so this setting might be ignored at runtime. Generally mobile-oriented graphics APIs (OpenGL ES, Metal) take advantage of these settings.
