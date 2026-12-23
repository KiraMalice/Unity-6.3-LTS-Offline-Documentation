---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetTangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetTangents.html"
source_sha256: aed3654151b2bcf53dbfd94fd7f72f82c591f894b78fb3b69bc2fa12caedafce
---

# [Mesh](Mesh.md).SetTangents

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetTangents(Vector4[] inTangents);
```

## Declaration

```csharp
public void SetTangents(List<Vector4> inTangents);
```

## Declaration

```csharp
public void SetTangents(NativeArray<T> inTangents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inTangents | Per-vertex tangents. |

### Description

Set the tangents of the Mesh.

Additional resources: [tangents](Mesh-tangents.md) property.

---

## Declaration

```csharp
public void SetTangents(Vector4[] inTangents,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetTangents(List<Vector4> inTangents,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetTangents(NativeArray<T> inTangents,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inTangents | Per-vertex tangents. |
| start | Index of the first element to take from the input array. |
| length | Number of elements to take from the input array. |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets the tangents of the Mesh, using a part of the input array.

This method behaves as if you called SetTangents with an array that is a slice of the whole array, starting at `start` index and being of a given `length`. The resulting Mesh has `length` amount of vertices.
