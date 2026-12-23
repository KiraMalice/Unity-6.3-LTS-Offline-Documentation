---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.GetCurrentAnimatorStateInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.GetCurrentAnimatorStateInfo.html"
source_sha256: 72cda6f4aa107646f5cd11e22faeed3554b9c5e4a3942123a2bd97475ae29aea
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).GetCurrentAnimatorStateInfo

## Declaration

```csharp
public AnimatorStateInfo GetCurrentAnimatorStateInfo(int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |

### Returns

**AnimatorStateInfo**
An [AnimatorStateInfo](AnimatorStateInfo.md) with the information on the current state.

### Description

Returns an [AnimatorStateInfo](AnimatorStateInfo.md) with the information on the current state.

Fetches the data from the current state in the AnimatorController. Use this to get details from the state, including accessing the state’s speed, length, name and other variables. For gathering information from the clips that the states hold, see [AnimatorControllerPlayable.GetCurrentAnimatorClipInfo](Animations.AnimatorControllerPlayable.GetCurrentAnimatorClipInfo.md).
