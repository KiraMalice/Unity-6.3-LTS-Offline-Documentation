---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.SolveIK.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.SolveIK.html"
source_sha256: c9fb372026548eb8ef8fd04580ebbfa67fef38190a747202778b31d6cd2c9b7b
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).SolveIK

## Declaration

```csharp
public void SolveIK();
```

### Description

Execute the IK solver.

The humanoid IK solver is executed using the IK goal position, rotation, and weight currently set in the [AnimationHumanStream](Animations.AnimationHumanStream.md).

```csharp
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

public struct IKJob : IAnimationJob
{
    public TransformSceneHandle effector;
    public PropertySceneHandle positionWeight;
    public PropertySceneHandle rotationWeight;

    public void ProcessRootMotion(AnimationStream stream) {}

    public void ProcessAnimation(AnimationStream stream)
    {
        AnimationHumanStream humanStream = stream.AsHuman();
        if (effector.IsValid(stream) && positionWeight.IsValid(stream) && rotationWeight.IsValid(stream))
        {
            humanStream.SetGoalPosition(AvatarIKGoal.LeftFoot, effector.GetPosition(stream));
            humanStream.SetGoalRotation(AvatarIKGoal.LeftFoot, effector.GetRotation(stream));
            humanStream.SetGoalWeightPosition(AvatarIKGoal.LeftFoot, positionWeight.GetFloat(stream));
            humanStream.SetGoalWeightRotation(AvatarIKGoal.LeftFoot, rotationWeight.GetFloat(stream));
        }

        humanStream.SolveIK();
    }
}
```
