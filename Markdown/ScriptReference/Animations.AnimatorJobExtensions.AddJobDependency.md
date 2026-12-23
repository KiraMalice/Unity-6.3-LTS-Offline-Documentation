---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.AddJobDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.AddJobDependency.html"
source_sha256: ef22e4398a6713e97b0286bcf6f16bed009eb9b952398316e745aea5674e3fc6
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).AddJobDependency

## Declaration

```csharp
public static void AddJobDependency(Animator animator,
Unity.Jobs.JobHandle jobHandle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |
| jobHandle | The [JobHandle](Unity.Jobs.JobHandle.md) of the job that needs to run before animator jobs. |

### Description

Creates a dependency between animator jobs and the job represented by the supplied job handle. To add multiple job dependencies, call this method for each job that need to run before the Animator's jobs.

After each update the [Animator](Animator.md) dependencies are flushed.

```csharp
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

using Unity.Collections;
using Unity.Jobs;

public class MyMonoBehaviour : MonoBehaviour
{
    NativeArray<int> input0;
    NativeArray<int> input1;
    NativeArray<int> output;

    PlayableGraph graph;
    Animator animator;

    public struct SumDataForJob : IJob
    {
        [ReadOnly]
        public NativeArray<int> input0;

        [ReadOnly]
        public NativeArray<int> input1;

        public NativeArray<int> output;

        public void Execute()
        {
            for (var i = 0; i < output.Length; ++i)
                output[i] = input0[i] + input1[i];
        }
    }

    public struct MyAnimationJob : IAnimationJob
    {
        [ReadOnly]
        public NativeArray<int> input;

        public float            sum;

        public void ProcessRootMotion(AnimationStream stream)
        {
            sum = 0;
            for (var i = 0; i < input.Length; ++i)
                sum += input[i];
        }

        public void ProcessAnimation(AnimationStream stream) {}
    }

    public void Start()
    {
        input0 = new NativeArray<int>(10, Allocator.Persistent);
        input1 = new NativeArray<int>(10, Allocator.Persistent);
        output = new NativeArray<int>(10, Allocator.Persistent);

        for (var i = 0; i < output.Length; i++)
        {
            input0[i] = i;
            input1[i] = 10 * i;
            output[i] = 0;
        }

        animator = gameObject.AddComponent<Animator>();

        graph = PlayableGraph.Create();
        var myAnimationJob = new MyAnimationJob();
        myAnimationJob.input = output;

        var scriptPlayable = AnimationScriptPlayable.Create(graph, myAnimationJob);
        var playableOutput = AnimationPlayableOutput.Create(graph, "output", animator);

        playableOutput.SetSourcePlayable(scriptPlayable);
        graph.Play();
    }

    public void Update()
    {
        SumDataForJob sumJob;
        sumJob.input0 = input0;
        sumJob.input1 = input1;
        sumJob.output = output;

        var jobHandle = sumJob.Schedule();
        animator.AddJobDependency(jobHandle);
    }

    public void OnDestroy()
    {
        graph.Destroy();
        input0.Dispose();
        input1.Dispose();
        output.Dispose();
    }
}
```
