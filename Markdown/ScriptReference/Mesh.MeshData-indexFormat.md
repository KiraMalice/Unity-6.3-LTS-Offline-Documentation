---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData-indexFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData-indexFormat.html"
source_sha256: 789487c807acbebcdbcbb04e26be1c3a973302b287d65e3fbf0259046899499e
---

# [Mesh.MeshData](Mesh.MeshData.md).indexFormat

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.IndexFormat indexFormat;
```

### Description

Gets the format of the index buffer data in the `MeshData`. (Read Only)

A Mesh's index buffer format can be either 16 bit (which supports up to 65535 vertices), or 32 bit (which supports up to 4 billion vertices).
The default index format is 16 bit, which requires less memory and bandwidth and is more widely supported than 32 bit.
Note that GPU support for 32 bit indices is not guaranteed on all platforms; for example Android devices with Mali-400 GPUs do not support them. When using 32 bit indices on such a platform, Unity logs a warning message and does not render the Mesh.
Additional resources: [IndexFormat](Rendering.IndexFormat.md), [Mesh.indexFormat](Mesh-indexFormat.md), [GetIndices](Mesh.MeshData.GetIndices.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
