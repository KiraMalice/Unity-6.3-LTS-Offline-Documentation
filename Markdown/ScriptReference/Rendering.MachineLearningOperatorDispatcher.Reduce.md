---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorDispatcher.Reduce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorDispatcher.Reduce.html"
source_sha256: b41ea5bb87b0c01badb9319538e347d3619421fb0e0aa83381af66338fa823c1
---

# [MachineLearningOperatorDispatcher](Rendering.MachineLearningOperatorDispatcher.md).Reduce

## Declaration

```csharp
public static void Reduce(Rendering.CommandBuffer cb,
Rendering.MachineLearningOperator op,
ComputeBuffer X,
ComputeBuffer O);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cb | The command buffer. |
| op | The reduce machine learning operator handle. |
| X | The input tensor. |
| O | The output tensor. |

### Description

Executes the reduce operator.
