---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.MuscleHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.MuscleHandle.html"
source_sha256: 19146c6dcd3f83756a81bcb3b00a898cd90c0ffcd23ed69ff49afcd9aec3cd45
---

# MuscleHandle

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Handle for a muscle in the [AnimationHumanStream](Animations.AnimationHumanStream.md).

MuscleHandle can only be used on [AnimationHumanStream](Animations.AnimationHumanStream.md), otherwise an `InvalidOperationException` is thrown.

```csharp
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

public struct MuscleHandleExampleJob : IAnimationJob
{
    public MuscleHandle muscleHandle;

    public void ProcessRootMotion(AnimationStream stream) {}
    public void ProcessAnimation(AnimationStream stream)
    {
        AnimationHumanStream humanStream = stream.AsHuman();

        // Get a muscle value.
        float muscleValue = humanStream.GetMuscle(muscleHandle);

        // Set a muscle value.
        humanStream.SetMuscle(muscleHandle, muscleValue);
    }
}

[RequireComponent(typeof(Animator))]
public class MuscleHandleExample : MonoBehaviour
{
    void Start()
    {
        var graph = PlayableGraph.Create();
        var output = AnimationPlayableOutput.Create(graph, "output", GetComponent<Animator>());

        var job = new MuscleHandleExampleJob();
        job.muscleHandle = new MuscleHandle(HumanPartDof.LeftArm, ArmDof.HandDownUp);

        var scriptPlayable = AnimationScriptPlayable.Create(graph, job);
        output.SetSourcePlayable(scriptPlayable);

        graph.Evaluate(1.0f);

        graph.Destroy();
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [muscleHandleCount](Animations.MuscleHandle-muscleHandleCount.md) | The total number of DoF parts in a humanoid. (Read Only) |

### Properties

| Property | Description |
| --- | --- |
| [dof](Animations.MuscleHandle-dof.md) | The muscle human sub-part. (Read Only) |
| [humanPartDof](Animations.MuscleHandle-humanPartDof.md) | The muscle human part. (Read Only) |
| [name](Animations.MuscleHandle-name.md) | The name of the muscle. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [MuscleHandle](Animations.MuscleHandle-ctor.md) | The different constructors that creates the muscle handle. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetMuscleHandles](Animations.MuscleHandle.GetMuscleHandles.md) | Fills the array with all the possible muscle handles on a humanoid. |
