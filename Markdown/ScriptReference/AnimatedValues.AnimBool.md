---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatedValues.AnimBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatedValues.AnimBool.html"
source_sha256: 33f0d27762d73c6d737c70211fdffc33b3778f7fbc2840b77638bd894843dc74
---

# AnimBool

class in
UnityEditor.AnimatedValues

/

Inherits from:[AnimatedValues.BaseAnimValueNonAlloc\_1](AnimatedValues.BaseAnimValueNonAlloc_1.md)

## Declaration

```csharp

```

### Description

Lerp from 0 - 1.

When value is 0 returns false, when value > 0.5 returns true. Animated using [Mathf.Lerp](Mathf.Lerp.md).

### Properties

| Property | Description |
| --- | --- |
| [faded](AnimatedValues.AnimBool-faded.md) | Retuns the float value of the tween. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimBool](AnimatedValues.AnimBool-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [Fade](AnimatedValues.AnimBool.Fade.md) | Returns a value between from and to depending on the current value of the bools animation. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetValue](AnimatedValues.AnimBool.GetValue.md) | Type specific implementation of BaseAnimValue\_1.GetValue. |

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
