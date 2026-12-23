---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.FindKernel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.FindKernel.html"
source_sha256: 651973c3816958a9c9c6fe778166bb5c237342606ff99f5017680dc8d1989407
---

# [ComputeShader](ComputeShader.md).FindKernel

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public int FindKernel(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of kernel function as defined in the compute shader source file. |

### Returns

**int**
The Kernel index. If the kernel is not found, Unity logs a "FindKernel failed" error message and raises an ArgumentException.

### Description

Find [ComputeShader](ComputeShader.md) kernel index.

A single compute shader can contain many "kernels" (functions that do the computation);
FindKernel returns kernel index given the name.  
  
Additional resources: [Dispatch](ComputeShader.Dispatch.md).

```csharp
using UnityEngine;

public class ComputeShaderExample : MonoBehaviour
{
    public ComputeShader computeShader;

    void Start()
    {
        // Find the kernel named "CSMain" in the compute shader
        int kernelHandle = computeShader.FindKernel("CSMain");

        // Log the kernel index
        Debug.Log($"Kernel 'CSMain' found at index: {kernelHandle}");
    }
}
```
