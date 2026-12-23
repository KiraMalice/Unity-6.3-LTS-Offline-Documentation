---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.GetGoalRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.GetGoalRotation.html"
source_sha256: f427e4027c012b0c2147963111ccad06f6a4182124049b8bb8d6906f7acd7e7e
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).GetGoalRotation

## Declaration

```csharp
public Quaternion GetGoalRotation(AvatarIKGoal index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The AvatarIKGoal that is queried. |

### Returns

**Quaternion**
The rotation of this IK goal.

### Description

Returns the rotation of this IK goal in world space.

Some playable like [AnimationClipPlayable](Animations.AnimationClipPlayable.md) can generate IK goals. This function can be used to retrieve goal generate from a previous playable in the graph.
