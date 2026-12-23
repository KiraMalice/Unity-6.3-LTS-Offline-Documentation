---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.GetCurrentAnimatorClipInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.GetCurrentAnimatorClipInfo.html"
source_sha256: faa737d79054611ab9b62bf86bb65cbc52bd708569da641dde1e86e54943ea60
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).GetCurrentAnimatorClipInfo

## Declaration

```csharp
public AnimatorClipInfo[] GetCurrentAnimatorClipInfo(int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |

### Returns

**AnimatorClipInfo[]**
An array of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the current state.

### Description

Returns an array of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the current state of the given layer.
