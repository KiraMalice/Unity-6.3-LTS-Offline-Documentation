---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorFactory.Gemm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorFactory.Gemm.html"
source_sha256: 860d8c98df0ec27e883cbc6de586d094a279728f3e4006676e81bb985cf69d5b
---

# [MachineLearningOperatorFactory](Rendering.MachineLearningOperatorFactory.md).Gemm

## Declaration

```csharp
public static Rendering.MachineLearningOperator Gemm(Rendering.MachineLearningContext context,
ref GemmDescriptor desc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context for pooling compiled operators. |
| desc | The GEMM descriptor. |

### Returns

**MachineLearningOperator**
The created GEMM operator.

### Description

Creates a general matrix multiplication (GEMM) operator.
