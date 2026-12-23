---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationScriptPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationScriptPlayable.Create.html"
source_sha256: 48483a0795c55b72118a4911089d4bd9d6f79244a5c37268807bf1014a8718bf
---

# [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md).Create

## Declaration

```csharp
public static Animations.AnimationScriptPlayable Create(Playables.PlayableGraph graph,
T jobData,
int inputCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The PlayableGraph object that will own the AnimationScriptPlayable. |
| job | The [IAnimationJob](Animations.IAnimationJob.md) to execute when processing the playable. |
| inputCount | The number of inputs on the playable. |

### Returns

**AnimationScriptPlayable**
A new [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).

This playable contains a job implementing an [IAnimationJob](Animations.IAnimationJob.md). This interface defines two methods that will be called while processing the [PlayableGraph](Playables.PlayableGraph.md).  
  
Here is an example of how to create an [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md) with a simple [IAnimationJob](Animations.IAnimationJob.md):

```csharp
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

public struct AnimationJob : IAnimationJob
{
    public int userData;

    public void ProcessRootMotion(AnimationStream stream)
    {
        // This method is called during the root motion process pass.
    }

    public void ProcessAnimation(AnimationStream stream)
    {
        // This method is called during the animation process pass.
        Debug.Log(string.Format("Value of the userData: {0}", userData));
    }
}

[RequireComponent(typeof(Animator))]
public class AnimationScriptExample : MonoBehaviour
{
    PlayableGraph m_Graph;
    AnimationScriptPlayable m_AnimationScriptPlayable;

    void OnEnable()
    {
        m_Graph = PlayableGraph.Create("AnimationScriptExample");
        var output = AnimationPlayableOutput.Create(m_Graph, "ouput", GetComponent<Animator>());

        var animationJob = new AnimationJob();
        m_AnimationScriptPlayable = AnimationScriptPlayable.Create(m_Graph, animationJob);

        output.SetSourcePlayable(m_AnimationScriptPlayable);
        m_Graph.Play();
    }

    void Update()
    {
        var animationJob = m_AnimationScriptPlayable.GetJobData<AnimationJob>();
        ++animationJob.userData;
        m_AnimationScriptPlayable.SetJobData(animationJob);
    }

    void OnDisable()
    {
        m_Graph.Destroy();
    }
}
```

Additional resources: [IAnimationJob](Animations.IAnimationJob.md), [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).
