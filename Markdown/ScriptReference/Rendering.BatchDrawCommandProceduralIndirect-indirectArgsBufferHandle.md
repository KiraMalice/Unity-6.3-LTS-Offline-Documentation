---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-indirectArgsBufferHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-indirectArgsBufferHandle.html"
source_sha256: fd874ef204eb6fd580f09e488beeea614230775fb471f5cffd144afba19596ef
---

# [BatchDrawCommandProceduralIndirect](Rendering.BatchDrawCommandProceduralIndirect.md).indirectArgsBufferHandle

## Declaration

```csharp
public GraphicsBufferHandle indirectArgsBufferHandle;
```

### Description

[GraphicsBufferHandle](GraphicsBufferHandle.md) of the [GraphicsBuffer](GraphicsBuffer.md) from which the indirect draw command will be read.

If indexBufferHandle is default then the data at indirectArgsBufferOffset in the referenced buffer is interpreted as
an [IndirectDrawArgs](GraphicsBuffer.IndirectDrawArgs.md), and a non indexed indirect draw call will be issued.  
  
 If indexBufferHandle is not default the data will instead be interpreted as an [IndirectDrawIndexedArgs](GraphicsBuffer.IndirectDrawIndexedArgs.md)
and an indexed indirect draw call will be issued.
