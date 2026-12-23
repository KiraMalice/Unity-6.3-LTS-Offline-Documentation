---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshGenerationContext.DrawMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshGenerationContext.DrawMesh.html"
source_sha256: 8f582272d9c3591a87a72cd0bce19ffc2dc4e473761f427cdfdb4417d39e822d
---

# [MeshGenerationContext](UIElements.MeshGenerationContext.md).DrawMesh

## Declaration

```csharp
public void DrawMesh(NativeSlice<Vertex> vertices,
NativeSlice<ushort> indices,
Texture texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to be drawn. All referenced vertices must be initialized. |
| indices | The triangle list indices. Must be a multiple of 3. All indices must be initialized. |
| texture | An optional texture to be applied on the triangles. Pass null to rely on vertex colors only. |

### Description

Records a draw command with the provided triangle-list indexed mesh.

You can generate the mesh content later because the renderer doesn't immediately process the mesh. The mesh
content must be fully generated before you return from GenerateVisualContent, unless you call AddMeshGenerationJob.  
  
 The renderer will process the mesh when the following conditions are met:
- GenerateVisualContent has been called on all dirty VisualElements
- All registered generation dependencies have completed
- All deferred generation callbacks have been issued

---

## Declaration

```csharp
public void DrawMesh(NativeSlice<Vertex> vertices,
NativeSlice<ushort> indices,
Texture texture,
UIElements.TextureOptions textureOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to be drawn. All referenced vertices must be initialized. |
| indices | The triangle list indices. Must be a multiple of 3. All indices must be initialized. |
| texture | An optional texture to be applied on the triangles. Pass null to rely on vertex colors only. |
| textureOptions | Flags that apply to the provided texture for this draw call. |

### Description

Records a draw command with the provided triangle-list indexed mesh.

You can generate the mesh content later because the renderer doesn't immediately process the mesh. The mesh
content must be fully generated before you return from GenerateVisualContent, unless you call AddMeshGenerationJob.  
  
 The renderer will process the mesh when the following conditions are met:
- GenerateVisualContent has been called on all dirty VisualElements
- All registered generation dependencies have completed
- All deferred generation callbacks have been issued
