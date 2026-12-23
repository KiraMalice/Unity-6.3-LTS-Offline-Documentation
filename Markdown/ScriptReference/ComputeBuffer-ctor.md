---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer-ctor.html"
source_sha256: 6e41ee5b6555e39ca5d8d6950f27a1a40e666ab9b58c61453d9ef57cbeda17f1
---

# ComputeBuffer Constructor

## Declaration

```csharp
public ComputeBuffer(int count,
int stride);
```

## Declaration

```csharp
public ComputeBuffer(int count,
int stride,
ComputeBufferType type);
```

## Declaration

```csharp
public ComputeBuffer(int count,
int stride,
ComputeBufferType type,
ComputeBufferMode usage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | Number of elements in the buffer. |
| stride | Size of one element in the buffer, in bytes. Must be a multiple of 4 and less than 2048, and match the size of the buffer type in the shader. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information. |
| type | Type of the buffer, default is [ComputeBufferType.Default](ComputeBufferType.Default.md) (structured buffer). |
| usage | Usage mode of the buffer, default is ComputeBufferModeImmutable. |

### Description

Create a Compute Buffer.

Use [Release](ComputeBuffer.Release.md) to release the buffer when no longer needed.  
  
Additional resources: [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md), [ComputeShader](ComputeShader.md) class, [Shader.SetGlobalBuffer](Shader.SetGlobalBuffer.md), [Material.SetBuffer](Material.SetBuffer.md), [Compute Shaders](../Manual/class-ComputeShader.md).
