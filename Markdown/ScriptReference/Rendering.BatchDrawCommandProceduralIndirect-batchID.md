---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-batchID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-batchID.html"
source_sha256: 63917b7516b9a7310ec7c24636e7fc199e955ace9c3526cf71a97a00cf87cc17
---

# [BatchDrawCommandProceduralIndirect](Rendering.BatchDrawCommandProceduralIndirect.md).batchID

## Declaration

```csharp
public Rendering.BatchID batchID;
```

### Description

The batch ID that this draw command uses. Determines the metadata values that are available to a shader.

This determines the metadata values that are available to a shader and which Graphics buffer to bind as the `unity_DOTSInstanceData` buffer for the draw call. For more information, see [BatchRendererGroup](../Manual/batch-renderer-group#dots-instancing-shaders.html).
