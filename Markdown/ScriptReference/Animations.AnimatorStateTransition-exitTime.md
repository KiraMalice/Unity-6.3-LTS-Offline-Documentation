---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateTransition-exitTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateTransition-exitTime.html"
source_sha256: c2dc8b99c51813f07737d0562baf3d9d3c81af9352d18c3c5fc5677a4d150236
---

# [AnimatorStateTransition](Animations.AnimatorStateTransition.md).exitTime

## Declaration

```csharp
public float exitTime;
```

### Description

If [AnimatorStateTransition.hasExitTime](Animations.AnimatorStateTransition-hasExitTime.md) is true, **exitTime** represents the exact time at which the transition can take effect.  
This is represented in normalized time, so for example an exit time of 0.75 means that on the first frame where 75% of the animation has played, the Exit Time condition will be true. On the next frame, the condition will be false.  
For looped animations, transitions with exit times smaller than 1 will be evaluated every loop, so you can use this to time your transition with the proper timing in the animation, every loop.  
Transitions with exit times greater than one will be evaluated only once, so they can be used to exit at a specific time, after a fixed number of loops. For example, a transition with an exit time of 3.5 will be evaluated once, after three and a half loops.

**Known limitation:** You need at least one evaluation of your state before you can trigger an exitTime condition, meaning a transition with an exitTime of 0 will never be fired on the first frame.
