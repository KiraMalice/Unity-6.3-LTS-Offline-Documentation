---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningTensorShape-rank.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningTensorShape-rank.html"
source_sha256: 325c01c155ba62eab2f8e378a73364074b75f8ad340bedb71147c320d6c78b65
---

# [MachineLearningTensorShape](Rendering.MachineLearningTensorShape.md).rank

## Declaration

```csharp
public uint rank;
```

### Description

The rank of a [MachineLearningTensorShape](Rendering.MachineLearningTensorShape.md).

For example, a tensor of shape (5) has a rankof 1. A tensor of shape (7, 3, 5) has a rank of 3.  
  
Rank of 0 tensors are scalar values. To describe an empty tensor shape, use [NullTensor](Rendering.MachineLearningTensorShape.NullTensor.md).
