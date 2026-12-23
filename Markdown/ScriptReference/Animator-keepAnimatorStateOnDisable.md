---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-keepAnimatorStateOnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-keepAnimatorStateOnDisable.html"
source_sha256: 73c5fac4412b8b05d07d1942df2c0dfe1b6610eda83037cef0ff7e7072bf25c4
---

# [Animator](Animator.md).keepAnimatorStateOnDisable

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool keepAnimatorStateOnDisable;
```

### Description

Controls the behaviour of the Animator component when a GameObject is inactive.

Set to true to keep the current state of the Animator controller.  
Set to false to clear the current state of the Animator controller.  
The default value is false.  
  
  
When this property is set to true, the Animator also preserves the animated values for inactive GameObjects. For example, a GameObject's transform is animated from x=0 to x=3 while it is active. When this GameObject is inactive, it keeps the animated value x=3 instead of x=0.  
  
  
This property is serializable and can be saved in a Prefab.  
This property applies to the AnimatorController associated with the Animator. This property does not affect [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).
