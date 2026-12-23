---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.GetGoalPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.GetGoalPosition.html"
source_sha256: ac2061fe8fdb5213c7825cc4a27f6ca541454b684af3d4fe5d749550a709f39b
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).GetGoalPosition

## Declaration

```csharp
public Vector3 GetGoalPosition(AvatarIKGoal index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The AvatarIKGoal that is queried. |

### Returns

**Vector3**
The position of this IK goal.

### Description

Returns the position of this IK goal in world space.

Some playable like [AnimationClipPlayable](Animations.AnimationClipPlayable.md) can generate IK goals. This function can be used to retrieve goal generate from a previous playable in the graph.
