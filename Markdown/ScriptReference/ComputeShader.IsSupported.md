---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.IsSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.IsSupported.html"
source_sha256: 883f57d6a08a5fccc4aa3035af779dcf6621265ddb888149d3a749ec8cfd9ca8
---

# [ComputeShader](ComputeShader.md).IsSupported

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public bool IsSupported(int kernelIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| kernelIndex | Which kernel to query. |

### Returns

**bool**
True if the specified compute kernel is able to run on the current end user device, false otherwise.

### Description

Allows you to check whether the current end user device supports the features required to run the specified compute shader kernel.

The result of this call depends on which hardware requirements the compute shader in question is expected to rely on (as defined by the `#pragma require <requirement\_a> <requirement\_b> <requirement\_c> ...` shader syntax).
This method implicitly refers to the compute shader variant defined by the set of currently enabled shader keywords (the variant that would be run if [ComputeShader.Dispatch](ComputeShader.Dispatch.md) were called instead). This means that when the source code of the shader in question contains per-keyword requirements defined using the '#pragma require KEYWORD\_A KEYWORD\_B ... : <requirement\_a> <requirement\_b> <requirement\_c>...' syntax the result of [IsSupported](ComputeShader.IsSupported.md) might depend on which shader keywords are enabled.  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [Declaring and using shader keywords in HLSL](../Manual/SL-MultipleProgramVariants.md), [Targeting shader models and GPU features in HLSL](../Manual/SL-ShaderCompileTargets.md).
