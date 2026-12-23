---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorFactory.Conv.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorFactory.Conv.html"
source_sha256: c6a3646a3299d479d39f869dd7fa187b5beecd7b5b2d3589b6644504f3de1d52
---

# [MachineLearningOperatorFactory](Rendering.MachineLearningOperatorFactory.md).Conv

## Declaration

```csharp
public static Rendering.MachineLearningOperator Conv(Rendering.MachineLearningContext context,
ref ConvDescriptor desc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| desc | The convolution descriptor. |
| context | The context for pooling compiled operators. |

### Returns

**MachineLearningOperator**
The created convolution operator.

### Description

Creates a convolution operator.
