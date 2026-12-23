---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-indexBufferHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-indexBufferHandle.html"
source_sha256: be315ba7a88c8263d67b3f1c0fa0746753af9e994f10c2f402312d43b92bed1c
---

# [BatchDrawCommandProceduralIndirect](Rendering.BatchDrawCommandProceduralIndirect.md).indexBufferHandle

## Declaration

```csharp
public GraphicsBufferHandle indexBufferHandle;
```

### Description

Handle of an index buffer to use for indexed drawing.

If no buffer is provided the draws will be non indexed.  
  
 This changes how the data in the buffer pointed to by indirectArgsBufferHandle is interpreted.
