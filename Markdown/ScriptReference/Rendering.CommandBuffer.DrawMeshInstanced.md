---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawMeshInstanced.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawMeshInstanced.html"
source_sha256: d7df1d725b062d4a1208e2bae4df43d668fb53d8ed1790b8755ac6bec4306e6f
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawMeshInstanced

## Declaration

```csharp
public void DrawMeshInstanced(Mesh mesh,
int submeshIndex,
Material material,
int shaderPass,
Matrix4x4[] matrices,
int count,
MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void DrawMeshInstanced(Mesh mesh,
int submeshIndex,
Material material,
int shaderPass,
Matrix4x4[] matrices,
int count);
```

## Declaration

```csharp
public void DrawMeshInstanced(Mesh mesh,
int submeshIndex,
Material material,
int shaderPass,
Matrix4x4[] matrices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The [Mesh](Mesh.md) to draw. |
| submeshIndex | Which subset of the mesh to draw. This only applies to meshes that are composed of several materials. |
| material | [Material](Material.md) to use. |
| shaderPass | Which pass of the shader to use, or -1 which renders all passes. |
| matrices | The array of object transformation matrices. |
| count | The number of instances to be drawn. |
| properties | Additional Material properties to apply onto the Material just before this Mesh is drawn. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |

### Description

Adds a "draw mesh with instancing" command.  
  
The mesh will be just drawn once, it won't be per-pixel lit and will not cast or receive realtime shadows.  
  
The command will not immediately fail and throw an exception if [Material.enableInstancing](Material-enableInstancing.md) is false, but it will log an error and skips rendering each time the command is being executed if such a condition is detected.  
  
InvalidOperationException will be thrown if the current platform doesn't support this API (i.e. if GPU instancing is not available). See [SystemInfo.supportsInstancing](SystemInfo-supportsInstancing.md).

Additional resources: [DrawMesh](Rendering.CommandBuffer.DrawMesh.md), [Graphics.DrawMeshInstanced](Graphics.DrawMeshInstanced.md), [MaterialPropertyBlock](MaterialPropertyBlock.md).
