---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshGenerationNode.DrawMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshGenerationNode.DrawMesh.html"
source_sha256: 9f54a989a807dd926e6070789e3bca698340e123921a9bae305a8ac15cad0292
---

# [MeshGenerationNode](UIElements.MeshGenerationNode.md).DrawMesh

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
