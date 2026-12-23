---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatedValues.BaseAnimValueNonAlloc_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatedValues.BaseAnimValueNonAlloc_1.html"
source_sha256: 7af19aa22ce8a74a8e0d07cb2ea1c9f44ea3a189e48727139143e5307120f586
---

# BaseAnimValueNonAlloc<T0>

class in
UnityEditor.AnimatedValues

/

Inherits from:[AnimatedValues.BaseAnimValue\_1](AnimatedValues.BaseAnimValue_1.md)

## Declaration

```csharp

```

### Description

Abstract base class that provides an allocation free version of BaseAnimValue.

Abstract base class that provides an allocation free version of BaseAnimValue. See BaseAnimValue.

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
| [GetValue](AnimatedValues.BaseAnimValue_1.GetValue.md) | Abstract function to be overridden in derived types. Should return the current value of the animated value. |
| [StopAnim](AnimatedValues.BaseAnimValue_1.StopAnim.md) | Stop the animation and assign the given value. |
