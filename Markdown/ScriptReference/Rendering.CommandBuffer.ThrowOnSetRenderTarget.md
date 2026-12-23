---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ThrowOnSetRenderTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ThrowOnSetRenderTarget.html"
source_sha256: 0ef95b01801a6ca032d24d12bb64d519b4945d67c628cbd69bb15489fad16307
---

# [CommandBuffer](Rendering.CommandBuffer.md).ThrowOnSetRenderTarget

## Declaration

```csharp
public static bool ThrowOnSetRenderTarget;
```

### Description

Throw an exception when SetRenderTarget is recorded on a command buffer. This is mainly usefull when using native renderpasses to avoid inadvertently recording SetRenderTarget commands on the command buffer.
