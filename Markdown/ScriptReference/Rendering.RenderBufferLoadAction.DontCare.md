---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderBufferLoadAction.DontCare.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderBufferLoadAction.DontCare.html"
source_sha256: 36300476ed403962659be4e0b45f5052062ab7853799d864f2221ebe4a868193
---

# [RenderBufferLoadAction](Rendering.RenderBufferLoadAction.md).DontCare

## Declaration

```csharp

```

### Description

When this RenderBuffer is activated, the GPU is instructed not to care about the existing contents of that RenderBuffer. On tile-based GPUs this means that the RenderBuffer contents do not need to be loaded into the tile memory, providing a performance boost.
