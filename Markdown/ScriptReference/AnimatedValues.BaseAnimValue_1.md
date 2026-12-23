---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatedValues.BaseAnimValue_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatedValues.BaseAnimValue_1.html"
source_sha256: c87562e352f6ae7928c52e7dca22a4172d02cc89d38584d18d680fc94375a935
---

# BaseAnimValue<T0>

class in
UnityEditor.AnimatedValues

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

## Declaration

```csharp

```

### Description

Abstract base class for Animated Values.

Animated Values are an editor only concept for values that have a current value and a target. The value will tween towards the target at a given speed.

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
