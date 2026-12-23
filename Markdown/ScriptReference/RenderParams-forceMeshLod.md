---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderParams-forceMeshLod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderParams-forceMeshLod.html"
source_sha256: 80449f7e727945a5a33b535a6fa8857fd2ef9e6c3604041a843812be3a984e6d
---

# [RenderParams](RenderParams.md).forceMeshLod

## Declaration

```csharp
public int forceMeshLod;
```

### Description

Force Unity to use a specific Mesh LOD if the mesh has Mesh LODs.

If the value is -1, Unity uses the following:

- LOD0 at all times, if you use [Graphics.RenderMeshInstanced](Graphics.RenderMeshInstanced.md), [Graphics.RenderMeshIndirect](Graphics.RenderMeshIndirect.md), or [Graphics.RenderMeshPrimitives](Graphics.RenderMeshPrimitives.md)
- The default Mesh LOD selection method, if you use [Graphics.RenderMesh](Graphics.RenderMesh.md).
