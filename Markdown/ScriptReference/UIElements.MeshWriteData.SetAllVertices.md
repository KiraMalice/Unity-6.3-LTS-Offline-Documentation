---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshWriteData.SetAllVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshWriteData.SetAllVertices.html"
source_sha256: 761f458cdce38b41c18bde97ddb73400479cc0320ba70a38bd40f934b753acec
---

# [MeshWriteData](UIElements.MeshWriteData.md).SetAllVertices

## Declaration

```csharp
public void SetAllVertices(Vertex[] vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The array of vertices to copy from. The length of the array must match the allocated vertex count. |

### Description

Fills the values of the allocated vertices with values copied directly from an array.
When this method is called, it is not possible to use SetNextVertex to fill the allocated vertices array.

When this method is called, it is not possible to use SetNextVertex to fill the vertices.

---

## Declaration

```csharp
public void SetAllVertices(NativeSlice<Vertex> vertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The array of vertices to copy from. The length of the array must match the allocated vertex count. |

### Description

Fills the values of the allocated vertices with values copied directly from an array.
When this method is called, it is not possible to use SetNextVertex to fill the allocated vertices array.

When this method is called, it is not possible to use SetNextVertex to fill the vertices.
