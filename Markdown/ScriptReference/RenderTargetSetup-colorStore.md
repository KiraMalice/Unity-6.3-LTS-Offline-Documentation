---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTargetSetup-colorStore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTargetSetup-colorStore.html"
source_sha256: f4908fb4d7458d12a09b9aa266f798c7d124971c92549a5d24507bbaaa455d6a
---

# [RenderTargetSetup](RenderTargetSetup.md).colorStore

## Declaration

```csharp
public RenderBufferStoreAction[] colorStore;
```

### Description

Store Actions for Color Buffers. It will override any actions set on RenderBuffers themselves.

Please note that not all platforms have load/store actions, so this setting might be ignored at runtime. Generally mobile-oriented graphics APIs (OpenGL ES, Metal) take advantage of these settings.
