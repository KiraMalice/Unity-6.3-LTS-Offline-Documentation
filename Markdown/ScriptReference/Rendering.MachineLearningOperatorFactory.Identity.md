---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningOperatorFactory.Identity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningOperatorFactory.Identity.html"
source_sha256: 038ec63b9cedb4bbcb9457a15f767dda68e1f7df7721400b37f114d6aa3f9ecd
---

# [MachineLearningOperatorFactory](Rendering.MachineLearningOperatorFactory.md).Identity

## Declaration

```csharp
public static Rendering.MachineLearningOperator Identity(Rendering.MachineLearningContext context,
ref IdentityDescriptor desc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context for pooling compiled operators. |
| desc | The identity descriptor. |

### Returns

**MachineLearningOperator**
The created identity operator.

### Description

Creates an identity operator.
