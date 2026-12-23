---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetTarget.html"
source_sha256: 08c34d22c50415af26d23dd42c9ff8d61f349f9e2111916ce987dfa3b98b2514
---

# [Animator](Animator.md).SetTarget

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetTarget(AvatarTarget targetIndex,
float targetNormalizedTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetIndex | The avatar body part that is queried. |
| targetNormalizedTime | The current state Time that is queried. |

### Description

Sets an AvatarTarget and a targetNormalizedTime for the current state.

Once the frame is evaluated, use [Animator.targetPosition](Animator-targetPosition.md) and [Animator.targetRotation](Animator-targetRotation.md) to query the position and rotation.
