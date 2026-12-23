---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-keepAnimatorControllerStateOnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-keepAnimatorControllerStateOnDisable.html"
source_sha256: b8bc74b967a1d5a4803ce8d08f2839b86abf9040bb4f97602302936bb7f22c8d
---

**Method group is Obsolete**

# [Animator](Animator.md).keepAnimatorControllerStateOnDisable

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool keepAnimatorControllerStateOnDisable;
```

### Description

Controls the behaviour of the Animator component when a GameObject is disabled.

This property is obsolete, use [Animator.keepAnimatorStateOnDisable](Animator-keepAnimatorStateOnDisable.md) instead.  
  
  
Set to true to keep the current state of the Animator controller.  
Set to false to clear the current state of the Animator controller.  
The default value is false.  
  
  
This property is serializable and can be saved in a Prefab.  
This property applies to the AnimatorController associated with the Animator. This property does not affect [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).
