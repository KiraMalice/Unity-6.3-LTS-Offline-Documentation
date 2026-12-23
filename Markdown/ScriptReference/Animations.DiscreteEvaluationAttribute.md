---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.DiscreteEvaluationAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.DiscreteEvaluationAttribute.html"
source_sha256: 8aecbcbd2161b2706cea265520911f307b4470fd77d72e1e9a1209abaec5e830
---

# DiscreteEvaluationAttribute

class in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Use this attribute to indicate that a property will be evaluated as a discrete value during animation playback.

When a property is assigned the DiscreteEvaluation attribute, it is evaluated as a constant value during animation playback. This means that the property's value is neither interpolated between keys nor blended between clips. This affects the evaluation of related AnimationCurves and disables editing the Tangent mode in the Animation window: the [TangentMode](AnimationUtility.TangentMode.md) is set to Constant.  
  
Note: The DiscreteEvaluation attribute only supports positive integer values. If an Animation clip is created with a property that is assigned the DiscreteEvaluation attribute and this attribute is modified or removed, the Animation clip cannot be reused.

### Constructors

| Constructor | Description |
| --- | --- |
| [DiscreteEvaluationAttribute](Animations.DiscreteEvaluationAttribute-ctor.md) | Use this attribute to indicate that a property will be evaluated as a discrete value during animation playback. |
