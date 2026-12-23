---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TempMeshAllocator.AllocateTempMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TempMeshAllocator.AllocateTempMesh.html"
source_sha256: 7146d2b27e6b1c8a43c6884fc8c2f9a67b05f0974e899d09fee5b0a477052f09
---

# [TempMeshAllocator](UIElements.TempMeshAllocator.md).AllocateTempMesh

## Declaration

```csharp
public void AllocateTempMesh(int vertexCount,
int indexCount,
out NativeSlice<Vertex> vertices,
out NativeSlice<ushort> indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertexCount | The number of vertices to allocate, with a maximum limit of 65535 (or UInt16.MaxValue). |
| indexCount | The number of triangle list indices to allocate, where every three indices represent one triangle. Therefore, this value should always be a multiple of three. |
| vertices | The returned vertices. |
| indices | The returned indices. |

### Description

Allocates the specified number of vertices and indices from a temporary allocator.

You can only call this method during the mesh generation phase of the panel and shouldn't use it beyond.
