---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.Dispatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.Dispatch.html"
source_sha256: 94fd04d5fc70074cfe1662252cbf017cdfc81dfb2518d4030923830f3604363c
---

# [ComputeShader](ComputeShader.md).Dispatch

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void Dispatch(int kernelIndex,
int threadGroupsX,
int threadGroupsY,
int threadGroupsZ);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kernelIndex | Which kernel to execute. A single compute shader asset can have multiple kernel entry points. |
| threadGroupsX | Number of work groups in the X dimension. |
| threadGroupsY | Number of work groups in the Y dimension. |
| threadGroupsZ | Number of work groups in the Z dimension. |

### Description

Execute a compute shader.

This functions "runs" the compute shader, launching the indicated number of compute shader thread groups
in the X, Y and Z dimensions. Within each work group, a number of shader invocations ("threads") are made. The work group
size is specified in the compute shader itself (using "numthreads" HLSL attribute), and the total amount of compute
shader invocations is thus group count multiplied by the thread group size.
Work group size can be queried using [GetKernelThreadGroupSizes](ComputeShader.GetKernelThreadGroupSizes.md) function.  
  
Additional resources: [FindKernel](ComputeShader.FindKernel.md), [GetKernelThreadGroupSizes](ComputeShader.GetKernelThreadGroupSizes.md), [DispatchIndirect](ComputeShader.DispatchIndirect.md), [Compute Shaders](../Manual/class-ComputeShader.md).
