---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommand-batchID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommand-batchID.html"
source_sha256: 684d7254a7198f7c4fd213e291a20baa7c9bc19d854264402003d867b48b4f08
---

# [BatchDrawCommand](Rendering.BatchDrawCommand.md).batchID

## Declaration

```csharp
public Rendering.BatchID batchID;
```

### Description

The batch ID that this draw command uses. Determines the metadata values that are available to a shader.

This determines the metadata values that are available to a shader and which Graphics buffer to bind as the `unity_DOTSInstanceData` buffer for the draw call. For more information, see [BatchRendererGroup](../Manual/batch-renderer-group#dots-instancing-shaders.html).
