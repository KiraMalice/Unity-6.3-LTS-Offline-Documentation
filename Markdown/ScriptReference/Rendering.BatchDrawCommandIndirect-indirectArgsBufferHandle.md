---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandIndirect-indirectArgsBufferHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandIndirect-indirectArgsBufferHandle.html"
source_sha256: e60c895a881a5985848ef09309b95e092e0fd81ae0116a7a9fe1b5328ca6d168
---

# [BatchDrawCommandIndirect](Rendering.BatchDrawCommandIndirect.md).indirectArgsBufferHandle

## Declaration

```csharp
public GraphicsBufferHandle indirectArgsBufferHandle;
```

### Description

[GraphicsBufferHandle](GraphicsBufferHandle.md) of the [GraphicsBuffer](GraphicsBuffer.md) from which the indirect draw command will be read.

The data at indirectArgsBufferOffset in the referenced buffer is interpreted as an [IndirectDrawArgs](GraphicsBuffer.IndirectDrawArgs.md).
