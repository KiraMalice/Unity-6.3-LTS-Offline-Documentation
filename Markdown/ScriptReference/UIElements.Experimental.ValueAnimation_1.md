---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.ValueAnimation_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.ValueAnimation_1.html"
source_sha256: 12f0df1ef6c80331444a86a19a0e95cd9b98df98e5a1fd69d17318b9b61b9f5d
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ValueAnimation<T0>

class in
UnityEngine.UIElements.Experimental

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[IValueAnimation](UIElements.Experimental.IValueAnimation.md)

## Declaration

```csharp

```

### Description

Implementation object for transition animations.

### Properties

| Property | Description |
| --- | --- |
| [autoRecycle](UIElements.Experimental.ValueAnimation_1-autoRecycle.md) | Returns true if this animation object will be automatically returned to the instance pool after the animation has completed. |
| [durationMs](UIElements.Experimental.ValueAnimation_1-durationMs.md) | Duration of the animation in milliseconds. |
| [easingCurve](UIElements.Experimental.ValueAnimation_1-easingCurve.md) | Smoothing function related to this animation. Default value is Easing.OutQuad. |
| [from](UIElements.Experimental.ValueAnimation_1-from.md) | The animation start value. |
| [initialValue](UIElements.Experimental.ValueAnimation_1-initialValue.md) | Callback invoked when the from field has not been set, in order to retrieve the starting state of this animation. |
| [interpolator](UIElements.Experimental.ValueAnimation_1-interpolator.md) | Value interpolation method. |
| [isRunning](UIElements.Experimental.ValueAnimation_1-isRunning.md) | Tells if the animation is currently active. |
| [onAnimationCompleted](UIElements.Experimental.ValueAnimation_1-onAnimationCompleted.md) | Callback invoked when this animation has completed. |
| [to](UIElements.Experimental.ValueAnimation_1-to.md) | The animation end value. |
| [valueUpdated](UIElements.Experimental.ValueAnimation_1-valueUpdated.md) | Callback invoked after every value interpolation. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ValueAnimation\_1](UIElements.Experimental.ValueAnimation_1-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [Ease](UIElements.Experimental.ValueAnimation_1.Ease.md) | Sets the easing function. |
| [KeepAlive](UIElements.Experimental.ValueAnimation_1.KeepAlive.md) | Will not return the object to the instance pool when the animation has completed. |
| [OnCompleted](UIElements.Experimental.ValueAnimation_1.OnCompleted.md) | Sets a callback invoked when this animation has completed. |
| [Recycle](UIElements.Experimental.ValueAnimation_1.Recycle.md) | Returns this animation object into its object pool. |
| [Start](UIElements.Experimental.ValueAnimation_1.Start.md) | Starts the animation using this object's values. |
| [Stop](UIElements.Experimental.ValueAnimation_1.Stop.md) | Stops this animation. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](UIElements.Experimental.ValueAnimation_1.Create.md) | Creates a new ValueAnimation object or returns an available one from it's instance pool. |
