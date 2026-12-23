---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.ApplyBuiltinRootMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.ApplyBuiltinRootMotion.html"
source_sha256: 9d1931754468f7da22b9569e20882c9eb42edd3c69dd664aef506383f3e09a6f
---

# [Animator](Animator.md).ApplyBuiltinRootMotion

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void ApplyBuiltinRootMotion();
```

### Description

Apply the default Root Motion.

Applies the default root motion. Use this in [MonoBehaviour.OnAnimatorMove](MonoBehaviour.OnAnimatorMove.md) or in [StateMachineBehaviour.OnStateMove](StateMachineBehaviour.OnStateMove.md) on frames where you don't want to handle the root motion manually.
