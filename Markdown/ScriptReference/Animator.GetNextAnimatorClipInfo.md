---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetNextAnimatorClipInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetNextAnimatorClipInfo.html"
source_sha256: 79ae97a65622eee746d8d2fb98e74f35423d7525e82896d4ebabc53be100580e
---

# [Animator](Animator.md).GetNextAnimatorClipInfo

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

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

---

## Declaration

```csharp
public void GetNextAnimatorClipInfo(int layerIndex,
List<AnimatorClipInfo> clips);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |
| clips | The list of [AnimatorClipInfo](AnimatorClipInfo.md) to fill. |

### Description

Fills `clips` with the list of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the next state of the given layer.

Additional resources: [GetNextAnimatorClipInfoCount](Animator.GetNextAnimatorClipInfoCount.md).
