---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetTextureFromGlobal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetTextureFromGlobal.html"
source_sha256: fba733f1111d0bd2f9d74b77f9688b19d59bbd0e873b30e05b189b8235e78c05
---

# [ComputeShader](ComputeShader.md).SetTextureFromGlobal

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetTextureFromGlobal(int kernelIndex,
string name,
string globalTextureName);
```

## Declaration

```csharp
public void SetTextureFromGlobal(int kernelIndex,
int nameID,
int globalTextureNameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kernelIndex | For which kernel the texture is being set. See [FindKernel](ComputeShader.FindKernel.md). |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Name of the buffer variable in shader code. |
| globalTextureName | Global texture property to assign to shader. |
| globalTextureNameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |

### Description

Set a texture parameter from a global texture property.

This function can either set a regular texture that is read in the
compute shader, or an output texture that is written into by the shader.
For an output texture, it has to be a [RenderTexture](RenderTexture.md) with random write
flag enabled, see [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md).  
  
Buffers and textures are set per-kernel. Use [FindKernel](ComputeShader.FindKernel.md) to find kernel index by function name.  
  
Additional resources: [FindKernel](ComputeShader.FindKernel.md), [SetBuffer](ComputeShader.SetBuffer.md), [SetTexture](ComputeShader.SetTexture.md), [Shader.SetGlobalTexture](Shader.SetGlobalTexture.md).

```csharp
// Assign the CameraMotionVectorsTexture global texture to a compute texture
using System;
using UnityEngine;

public class SampleBehaviour : MonoBehaviour
{
    public int renderTargetWidth;
    public int renderTargetHeight;
    ComputeShader myComputeShader;

    void ComputeUsingMotionVector()
    {
        int kKernelIndex = 0;

        myComputeShader.SetTextureFromGlobal(kKernelIndex, "computeTexture", "_CameraMotionVectorsTexture");
        myComputeShader.Dispatch(kKernelIndex, renderTargetWidth, renderTargetHeight, 1);
    }
}
```
