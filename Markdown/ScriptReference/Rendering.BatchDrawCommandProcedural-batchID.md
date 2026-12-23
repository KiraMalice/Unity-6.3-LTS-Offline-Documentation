---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProcedural-batchID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProcedural-batchID.html"
source_sha256: 921823a272ead6c4cbe552193bf138df4c5692d03d9dfe2b4a52e66c990b7ae6
---

# [BatchDrawCommandProcedural](Rendering.BatchDrawCommandProcedural.md).batchID

## Declaration

```csharp
public Rendering.BatchID batchID;
```

### Description

The batch ID that this draw command uses. Determines the metadata values that are available to a shader.

This determines the metadata values that are available to a shader and which Graphics buffer to bind as the `unity_DOTSInstanceData` buffer for the draw call. For more information, see [BatchRendererGroup](../Manual/batch-renderer-group#dots-instancing-shaders.html).
