---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteShapeRenderer.GetChannels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteShapeRenderer.GetChannels.html"
source_sha256: 6a5731f8cc8a6b513e1f96847248571d624a55fcb6efe4b035274f732823f735
---

# [SpriteShapeRenderer](U2D.SpriteShapeRenderer.md).GetChannels

## Declaration

```csharp
public void GetChannels(int dataSize,
out NativeArray<ushort> indices,
out NativeSlice<Vector3> vertices,
out NativeSlice<Vector2> texcoords);
```

## Declaration

```csharp
public void GetChannels(int dataSize,
out NativeArray<ushort> indices,
out NativeSlice<Vector3> vertices,
out NativeSlice<Vector2> texcoords,
out NativeSlice<Vector4> tangents);
```

## Declaration

```csharp
public void GetChannels(int dataSize,
out NativeArray<ushort> indices,
out NativeSlice<Vector3> vertices,
out NativeSlice<Vector2> texcoords,
out NativeSlice<Vector4> tangents,
out NativeSlice<Vector3> normals);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dataSize | Size to be reserved for the NativeArray. |
| indices | NativeArray of indices. |
| vertices | NativeSlice of vertices. |
| texcoords | NativeSlice of texture coordinate for channel 0. |
| tangents | NativeSlice of tangents. |
| normals | NativeSlice of normals. |

### Description

Get/Set an array of mesh data of SpriteShapeRenderer.
