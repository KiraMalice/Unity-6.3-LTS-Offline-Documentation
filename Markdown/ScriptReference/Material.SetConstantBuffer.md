---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetConstantBuffer.html"
source_sha256: 46987005f3ada478fface66f5267629137ca98c6c7d9f79ab8266fe14408179a
---

# [Material](Material.md).SetConstantBuffer

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetConstantBuffer(string name,
ComputeBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(int nameID,
ComputeBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(string name,
GraphicsBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(int nameID,
GraphicsBuffer value,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the constant buffer to override. |
| value | The ComputeBuffer to override the constant buffer values with, or null to remove binding. |
| offset | Offset in bytes from the beginning of the buffer to bind. Must be a multiple of [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md), or 0 if that value is 0. |
| size | The number of bytes to bind. |
| nameID | The shader property ID of the constant buffer to override. |

### Description

Sets a [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) as a named constant buffer for the material.

You can use this method to override all of the parameters in a shader constant buffer with the contents of a [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md).  
  
To use this method, the following must be true:

- The [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) must have been created with a corresponding [ComputeBufferType.Constant](ComputeBufferType.Constant.md) or [GraphicsBuffer.Target.Constant](GraphicsBuffer.Target.Constant.md) flag.
- All the shader variants for this Material must use the same constant buffer layout for the given constant buffer.
- The data layout of the constant buffer must match exactly the data provided in the buffer.

The data layout of the constant buffer may be different depending on the graphics API. This means `SetConstantBuffer` might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.  
  
After this function has been called with a non-null ComputeBuffer or GraphicsBuffer, you can no longer manually set the value of a variable inside the overridden constant buffer. Calls to [Material.SetFloat](Material.SetFloat.md) and similar where the given property name ID points to a variable inside the overridden constant buffer will have no effect.
