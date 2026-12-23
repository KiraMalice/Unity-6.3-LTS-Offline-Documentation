---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatedValues.AnimVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatedValues.AnimVector3.html"
source_sha256: cf307b989eaa91367e25ab51393e3ecfcb2c36ffe86f7ef16a7617a9d2b85edc
---

# AnimVector3

class in
UnityEditor.AnimatedValues

/

Inherits from:[AnimatedValues.BaseAnimValueNonAlloc\_1](AnimatedValues.BaseAnimValueNonAlloc_1.md)

## Declaration

```csharp

```

### Description

An animated Vector3 value.

Animated using [Vector3.Lerp](Vector3.Lerp.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimVector3](AnimatedValues.AnimVector3-ctor.md) | Constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetValue](AnimatedValues.AnimVector3.GetValue.md) | Type specific implementation of BaseAnimValue\_1.GetValue. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [isAnimating](AnimatedValues.BaseAnimValue_1-isAnimating.md) | Is the value currently animating. |
| [speed](AnimatedValues.BaseAnimValue_1-speed.md) | Speed of the tween. |
| [target](AnimatedValues.BaseAnimValue_1-target.md) | Target to tween towards. |
| [value](AnimatedValues.BaseAnimValue_1-value.md) | Current value of the animation. |
| [valueChanged](AnimatedValues.BaseAnimValue_1-valueChanged.md) | Callback while the value is changing. |

### Protected Methods

| Method | Description |
| --- | --- |
| [BeginAnimating](AnimatedValues.BaseAnimValue_1.BeginAnimating.md) | Begin an animation moving from the start value to the target value. |
| [StopAnim](AnimatedValues.BaseAnimValue_1.StopAnim.md) | Stop the animation and assign the given value. |
