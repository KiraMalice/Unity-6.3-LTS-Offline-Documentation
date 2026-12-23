---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatedValues.AnimQuaternion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatedValues.AnimQuaternion.html"
source_sha256: 8f13c83a7fa72461b3bfc324ac8f92712b5758695e18b478a6677abbef86de02
---

# AnimQuaternion

class in
UnityEditor.AnimatedValues

/

Inherits from:[AnimatedValues.BaseAnimValueNonAlloc\_1](AnimatedValues.BaseAnimValueNonAlloc_1.md)

## Declaration

```csharp

```

### Description

An animated Quaternion value.

Animated using [Quaternion.Slerp](Quaternion.Slerp.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimQuaternion](AnimatedValues.AnimQuaternion-ctor.md) | Constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetValue](AnimatedValues.AnimQuaternion.GetValue.md) | Type specific implementation of BaseAnimValue\_1.GetValue. |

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
