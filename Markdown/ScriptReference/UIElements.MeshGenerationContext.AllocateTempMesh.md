---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshGenerationContext.AllocateTempMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshGenerationContext.AllocateTempMesh.html"
source_sha256: 7155750a1af31c0a543abfd142b3bf5bf415e7b9f6adb2c971401f080c68888f
---

# [MeshGenerationContext](UIElements.MeshGenerationContext.md).AllocateTempMesh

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
| vertexCount | The number of vertices to allocate. The maximum is 65535 (or UInt16.MaxValue). |
| indexCount | The number of triangle list indices to allocate. Each 3 indices represent one triangle, so this value should be multiples of 3. |
| vertices | The returned vertices. |
| indices | The returned indices. |

### Description

Allocates the specified number of vertices and indices from a temporary allocator.

You can only call this method during the mesh generation phase of the panel and shouldn't use it beyond.
