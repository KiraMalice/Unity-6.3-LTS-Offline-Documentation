---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.GetGoalLocalPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.GetGoalLocalPosition.html"
source_sha256: c4f8254ea7002c899f4fd2517c6dc28bc3ead5636b4a849175393e6758dd2d50
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).GetGoalLocalPosition

## Declaration

```csharp
public Vector3 GetGoalLocalPosition(AvatarIKGoal index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The AvatarIKGoal that is queried. |

### Returns

**Vector3**
The position of this IK goal.

### Description

Returns the position of this IK goal relative to the root.

Some playable like [AnimationClipPlayable](Animations.AnimationClipPlayable.md) can generate IK goals. This function can be used to retrieve goal generate from a previous playable in the graph.
