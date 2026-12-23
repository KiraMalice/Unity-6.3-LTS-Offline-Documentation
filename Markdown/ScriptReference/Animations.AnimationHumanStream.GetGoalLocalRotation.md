---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.GetGoalLocalRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.GetGoalLocalRotation.html"
source_sha256: 43cdfeba317fcad1587280966e15ad078c0043e8ba5752f7b8db895c91212cef
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).GetGoalLocalRotation

## Declaration

```csharp
public Quaternion GetGoalLocalRotation(AvatarIKGoal index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The AvatarIKGoal that is queried. |

### Returns

**Quaternion**
The rotation of this IK goal.

### Description

Returns the rotation of this IK goal relative to the root.

Some playable like [AnimationClipPlayable](Animations.AnimationClipPlayable.md) can generate IK goals. This function can be used to retrieve goal generate from a previous playable in the graph.
