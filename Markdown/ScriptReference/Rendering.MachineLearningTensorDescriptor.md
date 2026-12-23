---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MachineLearningTensorDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MachineLearningTensorDescriptor.html"
source_sha256: 270a0d3fd82914fd91317e829791d1c568031d1def56bcb100ad5ea06d8355df
---

# MachineLearningTensorDescriptor

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This struct contains all the information required to describe an input or output tensor for a machine learning operator.

### Properties

| Property | Description |
| --- | --- |
| [dataType](Rendering.MachineLearningTensorDescriptor-dataType.md) | The data type of the tensor. |
| [shape](Rendering.MachineLearningTensorDescriptor-shape.md) | The shape of the tensor. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MachineLearningTensorDescriptor](Rendering.MachineLearningTensorDescriptor-ctor.md) | Create a new tensor descriptor. |

### Static Methods

| Method | Description |
| --- | --- |
| [NullTensor](Rendering.MachineLearningTensorDescriptor.NullTensor.md) | Creates a descriptor for tensor without data. You can use it to represent optional tensor descriptors in MachineLearningOperatorFactory operator descriptors. |
