---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetUVs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetUVs.html"
source_sha256: d16818100eca375817bb76d489544ced6caca85f5ab86add0c4f5881ade422ad
---

# [Mesh](Mesh.md).GetUVs

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetUVs(int channel,
List<Vector2> uvs);
```

## Declaration

```csharp
public void GetUVs(int channel,
List<Vector3> uvs);
```

## Declaration

```csharp
public void GetUVs(int channel,
List<Vector4> uvs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| channel | The UV channel, in [0..7] range. |
| uvs | A list to populate with the UVs. |

### Description

Gets the texture coordinates (UVs) stored in a given channel.

Gets the UVs as a List of either [Vector2](Vector2.md), [Vector3](Vector3.md), or [Vector4](Vector4.md). 2 dimensional (Vector2) data is the most common use case, but 3 or 4 dimensional data is sometimes used for special shader effects.  
  
Unity stores UVs in 0-1 space. [0,0] represents the bottom-left corner of the texture, and [1,1] represents the top-right. Values are not clamped; you can use values below 0 and above 1 if needed.  
  
A `channel` value of 0 corresponds to the channel that is commonly called "UV0", and maps to the shader semantic `TEXCOORD0`. A `channel` value of 1 returns the channel that is commonly called "UV1", and maps to the shader semantic `TEXCOORD1`. This continues up to and including a `channel` value of 7.  
  
By default, Unity uses the first channel (UV0) to store UVs for regular textures such as diffuse maps and specular maps. Unity can use the second channel (UV1) to store baked lightmap UVs, and the third channel (UV2) to store input data for real-time lightmap UVs. For more information on lightmap UVs and how Unity uses these channels, [Lightmap UVs](../Manual/LightingGiUvs.md).  
  
**Note:** You can also access UV data using [uv](Mesh-uv.md) for UV0, [uv2](Mesh-uv2.md) for UV1, [uv3](Mesh-uv3.md) for UV2, and so on up to [uv8](Mesh-uv8.md). However, this older way of working is not recommended; the properties are less user-friendly than this function and [SetUVs](Mesh.SetUVs.md), and they also cause heap allocations.  
  
Additional resources: [uv](Mesh-uv.md), [SetUVs](Mesh.SetUVs.md), [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
