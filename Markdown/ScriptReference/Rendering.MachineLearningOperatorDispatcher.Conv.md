---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorDispatcher.Conv.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorDispatcher.Conv.html"
source_sha256: 087be65e6a4a66da19aff7d9aaf1ab127e03d2d9f0889b399e83505ae725b77c
---

# [MachineLearningOperatorDispatcher](Rendering.MachineLearningOperatorDispatcher.md).Conv

## Declaration

```csharp
public static void Conv(Rendering.CommandBuffer cb,
Rendering.MachineLearningOperator op,
ComputeBuffer X,
ComputeBuffer K,
ComputeBuffer B,
ComputeBuffer O);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cb | The command buffer. |
| op | The convolution machine learning operator. |
| X | The input tensor. |
| K | The kernel tensor. |
| B | The optional bias tensor. |
| O | The output tensor. |

### Description

Executes the convolution operator.
