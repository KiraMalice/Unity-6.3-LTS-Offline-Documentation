---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeTextureParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeTextureParam.html"
source_sha256: 1bd7860c59b287395d8fa91863bae44c4aa2600385778fff17f41ef3ae9621dc
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeTextureParam

## Declaration

```csharp
public void SetComputeTextureParam(ComputeShader computeShader,
int kernelIndex,
string name,
Rendering.RenderTargetIdentifier rt);
```

## Declaration

```csharp
public void SetComputeTextureParam(ComputeShader computeShader,
int kernelIndex,
int nameID,
Rendering.RenderTargetIdentifier rt);
```

## Declaration

```csharp
public void SetComputeTextureParam(ComputeShader computeShader,
int kernelIndex,
string name,
Rendering.RenderTargetIdentifier rt,
int mipLevel);
```

## Declaration

```csharp
public void SetComputeTextureParam(ComputeShader computeShader,
int kernelIndex,
int nameID,
Rendering.RenderTargetIdentifier rt,
int mipLevel);
```

## Declaration

```csharp
public void SetComputeTextureParam(ComputeShader computeShader,
int kernelIndex,
string name,
Rendering.RenderTargetIdentifier rt,
int mipLevel,
Rendering.RenderTextureSubElement element);
```

## Declaration

```csharp
public void SetComputeTextureParam(ComputeShader computeShader,
int kernelIndex,
int nameID,
Rendering.RenderTargetIdentifier rt,
int mipLevel,
Rendering.RenderTextureSubElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to set parameter for. |
| kernelIndex | Which kernel the texture is being set for. See [ComputeShader.FindKernel](ComputeShader.FindKernel.md). |
| name | Name of the texture variable in shader code. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| rt | Texture value or identifier to set, see [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md). |
| mipLevel | Optional mipmap level of the read-write texture. |
| element | Optional parameter that specifies the type of data to set from the RenderTexture. |

### Description

Adds a command to set a texture parameter on a [ComputeShader](ComputeShader.md).

Textures and buffers are set per-kernel. Use [ComputeShader.FindKernel](ComputeShader.FindKernel.md) to find kernel index by function name.
Please note that the mipLevel parameter is ignored unless the shader specifies a read-write (unordered access) texture.  
  
By specifying a `RenderTextureSubElement`, you can indicate which type of data to set from the RenderTexture. The possible options are: [RenderTextureSubElement.Color](Rendering.RenderTextureSubElement.Color.md), [RenderTextureSubElement.Depth](Rendering.RenderTextureSubElement.Depth.md), and [RenderTextureSubElement.Stencil](Rendering.RenderTextureSubElement.Stencil.md).  
  
Additional resources: [DispatchCompute](Rendering.CommandBuffer.DispatchCompute.md), [SetComputeFloatParam](Rendering.CommandBuffer.SetComputeFloatParam.md), [SetComputeFloatParams](Rendering.CommandBuffer.SetComputeFloatParams.md), [SetComputeIntParam](Rendering.CommandBuffer.SetComputeIntParam.md), [SetComputeIntParams](Rendering.CommandBuffer.SetComputeIntParams.md), [SetComputeMatrixParam](Rendering.CommandBuffer.SetComputeMatrixParam.md), [SetComputeMatrixArrayParam](Rendering.CommandBuffer.SetComputeMatrixArrayParam.md), [SetComputeVectorParam](Rendering.CommandBuffer.SetComputeVectorParam.md), [SetComputeVectorArrayParam](Rendering.CommandBuffer.SetComputeVectorArrayParam.md), [SetComputeBufferParam](Rendering.CommandBuffer.SetComputeBufferParam.md), [RenderTextureSubElement](Rendering.RenderTextureSubElement.md).
