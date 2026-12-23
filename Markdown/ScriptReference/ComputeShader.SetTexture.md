---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetTexture.html"
source_sha256: 3d9a25d5d9f6f8a663732bbbde31adfc9b9a0fec96ab2ed45d03f90d86143c2e
---

# [ComputeShader](ComputeShader.md).SetTexture

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetTexture(int kernelIndex,
string name,
Texture texture);
```

## Declaration

```csharp
public void SetTexture(int kernelIndex,
int nameID,
Texture texture);
```

## Declaration

```csharp
public void SetTexture(int kernelIndex,
string name,
Texture texture,
int mipLevel);
```

## Declaration

```csharp
public void SetTexture(int kernelIndex,
int nameID,
Texture texture,
int mipLevel);
```

## Declaration

```csharp
public void SetTexture(int kernelIndex,
string name,
RenderTexture texture,
int mipLevel,
Rendering.RenderTextureSubElement element);
```

## Declaration

```csharp
public void SetTexture(int kernelIndex,
int nameID,
RenderTexture texture,
int mipLevel,
Rendering.RenderTextureSubElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kernelIndex | For which kernel the texture is being set. See [FindKernel](ComputeShader.FindKernel.md). |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Name of the buffer variable in shader code. |
| texture | Texture to set. |
| mipLevel | Optional mipmap level of the read-write texture. |
| element | Optional parameter that specifies the type of data to set from the RenderTexture. |

### Description

Set a texture parameter.

This function can either set a regular texture that is read in the
compute shader, or an output texture that is written into by the shader.
For an output texture, it has to be a [RenderTexture](RenderTexture.md) with random write
flag enabled, see [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md).  
  
Please note that the mipLevel parameter is ignored unless the shader specifies a read-write (unordered access) texture.  
  
Buffers and textures are set per-kernel. Use [FindKernel](ComputeShader.FindKernel.md) to find kernel index by function name.  
  
By specifying a `RenderTextureSubElement`, you can indicate which type of data to set from the RenderTexture. The possible options are: [RenderTextureSubElement.Color](Rendering.RenderTextureSubElement.Color.md), [RenderTextureSubElement.Depth](Rendering.RenderTextureSubElement.Depth.md), and [RenderTextureSubElement.Stencil](Rendering.RenderTextureSubElement.Stencil.md).  
  
Additional resources: [FindKernel](ComputeShader.FindKernel.md), Additional resources: [SetFloat](ComputeShader.SetFloat.md), [SetFloats](ComputeShader.SetFloats.md), [SetInt](ComputeShader.SetInt.md), [SetInts](ComputeShader.SetInts.md), [SetBool](ComputeShader.SetBool.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetMatrix](ComputeShader.SetMatrix.md), [SetMatrixArray](ComputeShader.SetMatrixArray.md), [SetVector](ComputeShader.SetVector.md), [SetVectorArray](ComputeShader.SetVectorArray.md)., [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md), [RenderTextureSubElement](Rendering.RenderTextureSubElement.md).
