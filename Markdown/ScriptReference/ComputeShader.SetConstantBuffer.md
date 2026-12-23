---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetConstantBuffer.html"
source_sha256: 25155040b4ae4c1db94871492993e24367d351b565ba87c3f0e78cbd32146e06
---

# [ComputeShader](ComputeShader.md).SetConstantBuffer

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetConstantBuffer(int nameID,
ComputeBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(string name,
ComputeBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(int nameID,
GraphicsBuffer buffer,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(string name,
GraphicsBuffer buffer,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property name for the constant buffer in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| name | The name of the buffer to bind as constant buffer. |
| buffer | The buffer to bind as constant buffer. |
| offset | The offset in bytes from the beginning of the ComputeBuffer to bind. Must be a multiple of [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md), or 0 if that value is 0. |
| size | The number of bytes to bind. |

### Description

Sets a [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) as a named constant buffer for the ComputeShader.

You can use this method to override all of the parameters in a compute shader constant buffer with the contents of a [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md).  
  
To use this method, the following must be true:

- The [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) must have been created with a corresponding [ComputeBufferType.Constant](ComputeBufferType.Constant.md) or [GraphicsBuffer.Target.Constant](GraphicsBuffer.Target.Constant.md) flag.
- All the shader variants for this Material must use the same constant buffer layout for the given constant buffer.
- The data layout of the constant buffer must match exactly the data provided in the buffer.

If the above conditions are not met, the buffer might not be bound correctly and so regular parameters will be picked up. Alternatively visual artifacts might occur.  
  
The data layout of the constant buffer may be different depending on the graphics API. This means `SetConstantBuffer` might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.  
  
After this function has been called with a non-null ComputeBuffer or GraphicsBuffer, you can no longer manually set the value of a variable inside the overridden constant buffer. Calls to [ComputeShader.SetFloat](ComputeShader.SetFloat.md) and similar where the given property name ID points to a variable inside the overridden constant buffer will have no effect.  
  
Constant buffers are bound to all kernels in a [ComputeShader](ComputeShader.md).
