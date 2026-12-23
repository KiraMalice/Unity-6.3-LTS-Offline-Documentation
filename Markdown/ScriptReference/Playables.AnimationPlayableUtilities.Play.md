---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.AnimationPlayableUtilities.Play.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.AnimationPlayableUtilities.Play.html"
source_sha256: 691cbab9db148f672628026992ea17704a8f76a2c2c6c2c55a86a3c05ac81947
---

**Method group is Obsolete**

# [AnimationPlayableUtilities](Playables.AnimationPlayableUtilities.md).Play

## Declaration

```csharp
Obsolete 


public static void Play(Animator animator,
Playables.Playable playable,
Playables.PlayableGraph graph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | Target Animator. |
| playable | The Playable that will be played. |
| graph | The Graph that owns the Playable. |

### Description

Plays the [Playable](Playables.Playable.md) on the given Animator.  
  
 **Note:** This method is deprecated as it overrides the Time Update Mode of the Playable Graph. For an equivalent function, refer to the example below.

```csharp
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

public class Example
{
    void Play(Animator animator, Playable playable, PlayableGraph graph)
    {
        AnimationPlayableOutput playableOutput = AnimationPlayableOutput.Create(graph, "AnimationClip", animator);
        playableOutput.SetSourcePlayable(playable, 0);
        graph.SetTimeUpdateMode(DirectorUpdateMode.GameTime);
        graph.Play();
    }
}
```
