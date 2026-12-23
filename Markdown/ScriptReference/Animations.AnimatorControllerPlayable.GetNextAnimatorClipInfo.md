---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.GetNextAnimatorClipInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.GetNextAnimatorClipInfo.html"
source_sha256: 3910bef772fadfe39c4bea2d062bd719320fcde7d48aae98911a4f8008a6c680
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).GetNextAnimatorClipInfo

## Declaration

```csharp
public AnimatorClipInfo[] GetNextAnimatorClipInfo(int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |

### Returns

**AnimatorClipInfo[]**
An array of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the next state.

### Description

Returns an array of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the next state of the given layer.
