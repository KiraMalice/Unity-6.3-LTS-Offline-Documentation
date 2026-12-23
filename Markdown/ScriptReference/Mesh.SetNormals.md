---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetNormals.html"
source_sha256: e71bf80b155143ab095d1a6218315a7f083c13502f48bdd61bdb1733b4ecf6bf
---

# [Mesh](Mesh.md).SetNormals

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetNormals(Vector3[] inNormals);
```

## Declaration

```csharp
public void SetNormals(List<Vector3> inNormals);
```

## Declaration

```csharp
public void SetNormals(NativeArray<T> inNormals);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inNormals | Per-vertex normals. |

### Description

Set the normals of the Mesh.

Additional resources: [normals](Mesh-normals.md) property.

---

## Declaration

```csharp
public void SetNormals(Vector3[] inNormals,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetNormals(List<Vector3> inNormals,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetNormals(NativeArray<T> inNormals,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inNormals | Per-vertex normals. |
| start | Index of the first element to take from the input array. |
| length | Number of elements to take from the input array. |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets the vertex normals of the Mesh, using a part of the input array.

This method behaves as if you called SetNormals with an array that is a slice of the whole array, starting at `start` index and being of a given `length`. The resulting Mesh has `length` amount of vertices.
