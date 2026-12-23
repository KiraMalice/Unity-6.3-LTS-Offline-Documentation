---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.GetKernelThreadGroupSizes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.GetKernelThreadGroupSizes.html"
source_sha256: 698f46938e2eb4d9d889431159417834f9b0528430368384052a404b3b1e9bd1
---

# [ComputeShader](ComputeShader.md).GetKernelThreadGroupSizes

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void GetKernelThreadGroupSizes(int kernelIndex,
out uint x,
out uint y,
out uint z);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kernelIndex | Which kernel to query. A single compute shader asset can have multiple kernel entry points. |
| x | Thread group size in the X dimension. |
| y | Thread group size in the Y dimension. |
| z | Thread group size in the Z dimension. |

### Description

Get kernel thread group sizes.

Work group size for each compute shader kernel is specified in the shader code itself
(using "numthreads" HLSL attribute). Use this function to query it.  
  
Additional resources: [Dispatch](ComputeShader.Dispatch.md), [FindKernel](ComputeShader.FindKernel.md), [Compute Shaders](../Manual/class-ComputeShader.md).
