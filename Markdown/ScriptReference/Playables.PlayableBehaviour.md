---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.html"
source_sha256: a09901dd1a9902da0df4158f6a935d0f536e9c199730d426463e5f97d61e09bf
---

# PlayableBehaviour

class in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[IPlayableBehaviour](Playables.IPlayableBehaviour.md)

## Declaration

```csharp

```

### Description

PlayableBehaviour is the base class from which every custom playable script derives.

A PlayableBehaviour can be used to add user-defined behaviour to a [PlayableGraph](Playables.PlayableGraph.md).  
  
A PlayableBehaviour must be part of a branch of a [PlayableGraph](Playables.PlayableGraph.md) that is connected to an output to be active.  
  
In the following example, two [AnimationClip](AnimationClip.md) are controlled by two [AnimationClipPlayable](Animations.AnimationClipPlayable.md), which are blended by a [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md). A custom BlenderPlayableBehaviour is modifying the inputs weigth of the [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md) every frame.

```csharp
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

public class BlenderPlayableBehaviour : PlayableBehaviour
{
    public AnimationMixerPlayable mixerPlayable;

    public override void PrepareFrame(Playable playable, FrameData info)
    {
        float blend = Mathf.PingPong((float)playable.GetTime(), 1.0f);

        mixerPlayable.SetInputWeight(0, blend);
        mixerPlayable.SetInputWeight(1, 1.0f - blend);

        base.PrepareFrame(playable, info);
    }
}

public class PlayableBehaviourSample : MonoBehaviour
{
    PlayableGraph m_Graph;
    public AnimationClip clipA;
    public AnimationClip clipB;

    // Use this for initialization
    void Start()
    {
        // Create the PlayableGraph.
        m_Graph = PlayableGraph.Create();

        // Add an AnimationPlayableOutput to the graph.
        var animOutput = AnimationPlayableOutput.Create(m_Graph, "AnimationOutput", GetComponent<Animator>());

        // Add an AnimationMixerPlayable to the graph.
        var mixerPlayable = AnimationMixerPlayable.Create(m_Graph, 2);

        // Add two AnimationClipPlayable to the graph.
        var clipPlayableA = AnimationClipPlayable.Create(m_Graph, clipA);
        var clipPlayableB = AnimationClipPlayable.Create(m_Graph, clipB);

        // Add a custom PlayableBehaviour to the graph.
        // This behavior will change the weights of the mixer dynamically.
        var blenderPlayable = ScriptPlayable<BlenderPlayableBehaviour>.Create(m_Graph, 1);
        blenderPlayable.GetBehaviour().mixerPlayable = mixerPlayable;

        // Create the topology, connect the AnimationClipPlayable to the
        // AnimationMixerPlayable.  Also add the BlenderPlayableBehaviour.
        m_Graph.Connect(clipPlayableA, 0, mixerPlayable, 0);
        m_Graph.Connect(clipPlayableB, 0, mixerPlayable, 1);
        m_Graph.Connect(mixerPlayable, 0, blenderPlayable, 0);

        // Use the ScriptPlayable as the source for the AnimationPlayableOutput.
        // Since it's a ScriptPlayable, also set the source input port to make the
        // passthrough to the AnimationMixerPlayable.
        animOutput.SetSourcePlayable(blenderPlayable);
        animOutput.SetSourceInputPort(0);

        // Play the graph.
        m_Graph.Play();
    }

    private void OnDestroy()
    {
        // Destroy the graph once done with it.
        m_Graph.Destroy();
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [OnBehaviourPause](Playables.PlayableBehaviour.OnBehaviourPause.md) | This method is invoked when one of the following situations occurs: The effective play state during traversal is changed to PlayState.Paused. This state is indicated by FrameData.effectivePlayState. The PlayableGraph is stopped while the playable play state is Playing. This state is indicated by PlayableGraph.IsPlaying returning true. |
| [OnBehaviourPlay](Playables.PlayableBehaviour.OnBehaviourPlay.md) | This function is called when the Playable play state is changed to PlayState.Playing. |
| [OnGraphStart](Playables.PlayableBehaviour.OnGraphStart.md) | This function is called when the PlayableGraph that owns this PlayableBehaviour starts. |
| [OnGraphStop](Playables.PlayableBehaviour.OnGraphStop.md) | This function is called when the PlayableGraph that owns this PlayableBehaviour stops. |
| [OnPlayableCreate](Playables.PlayableBehaviour.OnPlayableCreate.md) | This function is called when the Playable that owns the PlayableBehaviour is created. |
| [OnPlayableDestroy](Playables.PlayableBehaviour.OnPlayableDestroy.md) | This function is called when the Playable that owns the PlayableBehaviour is destroyed. |
| [PrepareData](Playables.PlayableBehaviour.PrepareData.md) | This function is called during the PrepareData phase of the PlayableGraph. |
| [PrepareFrame](Playables.PlayableBehaviour.PrepareFrame.md) | This function is called during the PrepareFrame phase of the PlayableGraph. |
| [ProcessFrame](Playables.PlayableBehaviour.ProcessFrame.md) | This function is called during the ProcessFrame phase of the PlayableGraph. |
