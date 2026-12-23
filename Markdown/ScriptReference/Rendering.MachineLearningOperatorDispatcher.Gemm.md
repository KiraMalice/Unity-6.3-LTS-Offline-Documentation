---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorDispatcher.Gemm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorDispatcher.Gemm.html"
source_sha256: e4a28da05598fc3ec965db8c154a8a0349651e075fd4f4c6323cb45168cd0ba8
---

# [MachineLearningOperatorDispatcher](Rendering.MachineLearningOperatorDispatcher.md).Gemm

## Declaration

```csharp
public static void Gemm(Rendering.CommandBuffer cb,
Rendering.MachineLearningOperator op,
ComputeBuffer X,
ComputeBuffer Y,
ComputeBuffer Z,
ComputeBuffer O);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cb | The command buffer. |
| op | The machine learning operator. |
| X | The first input tensor. |
| Y | The second input tensor. |
| Z | The optional third input tensor. |
| O | The output tensor. |

### Description

Executes the general matrix multiplication (GEMM) operator.
