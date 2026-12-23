---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandIndirect-batchID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandIndirect-batchID.html"
source_sha256: 635ff4cdeec2e3ba65c11c0d1b36b978e3e723e6c729cbe446c6a663ec989485
---

# [BatchDrawCommandIndirect](Rendering.BatchDrawCommandIndirect.md).batchID

## Declaration

```csharp
public Rendering.BatchID batchID;
```

### Description

The batch ID that this draw command uses. Determines the metadata values that are available to a shader.

This determines the metadata values that are available to a shader and which Graphics buffer to bind as the `unity_DOTSInstanceData` buffer for the draw call. For more information, see [BatchRendererGroup](../Manual/batch-renderer-group#dots-instancing-shaders.html).
