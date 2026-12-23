---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorDispatcher.Identity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorDispatcher.Identity.html"
source_sha256: ab2cfd10af02471346084a8bc13cce5b14429deeb15f6f785bd342d70f61b21d
---

# [MachineLearningOperatorDispatcher](Rendering.MachineLearningOperatorDispatcher.md).Identity

## Declaration

```csharp
public static void Identity(Rendering.CommandBuffer cb,
Rendering.MachineLearningOperator op,
ComputeBuffer X,
ComputeBuffer O);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cb | The command buffer. |
| op | The identity machine learning operator handle. |
| X | The input tensor. |
| O | The output tensor. |

### Description

Executes the identity operator.
