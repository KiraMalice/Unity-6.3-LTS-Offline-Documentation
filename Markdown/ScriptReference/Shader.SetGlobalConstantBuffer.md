---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalConstantBuffer.html"
source_sha256: 69c78558916d941c3fb6d6b80ae8aacb878fdb73d0a5739b38ad722be790acca
---

# [Shader](Shader.md).SetGlobalConstantBuffer

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalConstantBuffer(string name,
ComputeBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public static void SetGlobalConstantBuffer(int nameID,
ComputeBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public static void SetGlobalConstantBuffer(string name,
GraphicsBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public static void SetGlobalConstantBuffer(int nameID,
GraphicsBuffer value,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the constant buffer retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the constant buffer to override. |
| value | The buffer to override the constant buffer values with, or null to remove binding. |
| offset | Offset in bytes from the beginning of the buffer to bind. Must be a multiple of [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md), or 0 if that value is 0. |
| size | The number of bytes to bind. |

### Description

Sets a [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) as a named constant buffer for all shader types.

See [Material.SetConstantBuffer](Material.SetConstantBuffer.md) for usage. If a constant buffer is bound both globally and per-material, the per-material buffer is used. However, if a constant buffer is bound globally, it overrides all shader parameters in all materials that reside in any constant buffer with the given name. Use this function with special caution, especially when you're using constant buffer names that are commonly used, as it may have unintended effects.
