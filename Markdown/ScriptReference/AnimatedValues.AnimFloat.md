---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatedValues.AnimFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatedValues.AnimFloat.html"
source_sha256: 99b5cd80de26eac7652624cf8900f6c4284e10897f38cb3d4e11e8fbc9d8b1f6
---

# AnimFloat

class in
UnityEditor.AnimatedValues

/

Inherits from:[AnimatedValues.BaseAnimValueNonAlloc\_1](AnimatedValues.BaseAnimValueNonAlloc_1.md)

## Declaration

```csharp

```

### Description

An animated float value.

Animated using [Mathf.Lerp](Mathf.Lerp.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimFloat](AnimatedValues.AnimFloat-ctor.md) | Constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetValue](AnimatedValues.AnimFloat.GetValue.md) | Type specific implementation of BaseAnimValue\_1.GetValue. |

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
