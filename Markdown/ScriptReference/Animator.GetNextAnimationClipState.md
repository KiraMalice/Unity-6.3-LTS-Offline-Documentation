---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetNextAnimationClipState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetNextAnimationClipState.html"
source_sha256: 43feccdc771eaf752ecb59d3ec2f1211e0f6c79837ed48b73d921015eb1e16c3
---

**Removed**

# [Animator](Animator.md).GetNextAnimationClipState

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
Obsolete 


public AnimationInfo[] GetNextAnimationClipState(int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer's index. |

### Description

Gets the list of AnimatorClipInfo currently played by the next state.

Only valid during a transition.
Additional resources: [AnimatorClipInfo](AnimatorClipInfo.md).
