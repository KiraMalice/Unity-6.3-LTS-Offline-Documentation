---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorFactory.Reduce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorFactory.Reduce.html"
source_sha256: 52253b81da1af0a5d34ee6853f972f32bd180f0e6ff9c2249e6ec02a26026437
---

# [MachineLearningOperatorFactory](Rendering.MachineLearningOperatorFactory.md).Reduce

## Declaration

```csharp
public static Rendering.MachineLearningOperator Reduce(Rendering.MachineLearningContext context,
ref ReduceDescriptor desc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context for pooling compiled operators. |
| desc | The reduce descriptor. |

### Returns

**MachineLearningOperator**
The created reduce operator.

### Description

Creates a reduce operator.
