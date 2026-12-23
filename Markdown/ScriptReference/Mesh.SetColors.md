---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetColors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetColors.html"
source_sha256: c8fa69e862b375f2aa26ef108ef2eeb8a4f276414a3118f2ca603fc609c590e6
---

# [Mesh](Mesh.md).SetColors

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetColors(Color32[] inColors);
```

## Declaration

```csharp
public void SetColors(Color[] inColors);
```

## Declaration

```csharp
public void SetColors(List<Color32> inColors);
```

## Declaration

```csharp
public void SetColors(List<Color> inColors);
```

## Declaration

```csharp
public void SetColors(NativeArray<T> inColors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inColors | Per-vertex colors. |

### Description

Set the per-vertex colors of the Mesh.

Unity internally stores Mesh data in the format matching the data you supply. For example, if you pass a [Color32](Color32.md) array
Unity will store each color in 4 bytes (low precision, 0..1 range); whereas if you pass a [Color](Color.md) array, Unity stores
each color in 16 bytes (full 32 bit float per color channel).  
  
If you use a `List`, Unity copies the values. If you change the `List`, the Mesh colors won't change unless you call `Mesh.SetColors` again.  
  
Additional resources: [colors](Mesh-colors.md), [colors32](Mesh-colors32.md) properties.

---

## Declaration

```csharp
public void SetColors(Color32[] inColors,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetColors(Color[] inColors,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetColors(List<Color32> inColors,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetColors(List<Color> inColors,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

## Declaration

```csharp
public void SetColors(NativeArray<T> inColors,
int start,
int length,
Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inColors | Per-vertex colors. |
| start | Index of the first element to take from the input array. |
| length | Number of elements to take from the input array. |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets the per-vertex colors of the Mesh, using a part of the input array.

This method behaves as if you called SetColors with an array that is a slice of the whole array, starting at `start` index and being of a given `length`. The resulting Mesh has `length` amount of vertices.
