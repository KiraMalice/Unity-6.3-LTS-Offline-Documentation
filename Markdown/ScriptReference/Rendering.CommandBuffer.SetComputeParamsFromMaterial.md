---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetComputeParamsFromMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetComputeParamsFromMaterial.html"
source_sha256: 684a9baa9ebc3fd6a324ccde0e56ceae1eaa9bed10441fb1c1f6af2ef1f9aeb3
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetComputeParamsFromMaterial

## Declaration

```csharp
public void SetComputeParamsFromMaterial(ComputeShader computeShader,
int kernelIndex,
Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | The [ComputeShader](ComputeShader.md) to set parameters for. |
| kernelIndex | The index of the kernel to set the material parameters. See [ComputeShader.FindKernel](ComputeShader.FindKernel.md). |
| material | The material to set the compute parameters. |

### Description

Sets the parameters for a compute shader kernel from a [Material](Material.md).

Use this function to copy over the properties of a material into a compute shader kernel.
