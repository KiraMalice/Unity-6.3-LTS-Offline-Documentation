---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.Playable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.Playable.html"
source_sha256: bfde989b35967ea7c415e567e31c8883ddb9dba280aa8935f2d29c7b1cdd7cb1
---

# Playable

struct in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[IPlayable](Playables.IPlayable.md)

## Declaration

```csharp

```

### Description

Playables are customizable runtime objects that can be connected together and are contained in a [PlayableGraph](Playables.PlayableGraph.md) to create complex behaviours.

Playables can be used to create complex and flexible data evaluation trees. Playables are nodes that can be connected together, after which each Playable can set the "weight" or "influence" of each of its children.  
  
The playables of the same graph are contained in a [PlayableGraph](Playables.PlayableGraph.md). A PlayableGraph can have several outputs, also called "players", which implement [IPlayableOutput](Playables.IPlayableOutput.md). The PlayableOutput takes the result of their source playable and apply it to an object in the Scene. For instance, the [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) is linked to a playable node in the graph (the "source playable") and to an [Animator](Animator.md) in the Scene. When the graph is played, the animation pose resulting of the graph evaluation is applied by the Animator. There are as many PlayableOutputs as there are different playable types: [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md), [AudioPlayableOutput](Audio.AudioPlayableOutput.md), [TexturePlayableOutput](Experimental.Playables.TexturePlayableOutput.md), [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md), etc...  
  
The ScriptPlayable<T> is a special kind of playable. It's main role is to be a "custom" playable. It is a templated struct where `T` must derived from [PlayableBehaviour](Playables.PlayableBehaviour.md). These custom PlayableBehaviours allow to write behaviours at specific moments in the graph evaluation (see [PlayableBehaviour.PrepareFrame](Playables.PlayableBehaviour.PrepareFrame.md) and [PlayableBehaviour.ProcessFrame](Playables.PlayableBehaviour.ProcessFrame.md)). A good example of a ScriptPlayable is the TimelinePlayable which is controlling the Timeline graph. It creates and links together the playables in charge of the tracks and the clips.  
  
When a [PlayableGraph](Playables.PlayableGraph.md) is played, each PlayableOutput will be traversed. During this traversal, it will call the PrepareFrame method on each Playable. This allows the Playable to "prepare itself for the next evaluation". It is during the PrepareFrame stage that each Playable can modify its children (either by adding new inputs or by removing some of them). This enables Playable to "spawn" new children branches in the Playable tree at runtime. This means that Playable trees are not static structures. They can adapt and change over time.  
  
Once the preparation is done, the PlayableOutputs are in charge of processing the result, that's why they are also called "players". In the case of an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md), the [Animator](Animator.md) is in charge of processing the graph. And in the case of a [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md), [PlayableBehaviour.ProcessFrame](Playables.PlayableBehaviour.ProcessFrame.md) will be called on each ScriptPlayable.  
  
**Note:** You can use the [PlayableExtensions](Playables.PlayableExtensions.md) methods on any struct implementing [IPlayable](Playables.IPlayable.md).  
  
**Note:** The Manual has detailed documentation about the [Playables API](../Manual/Playables.md).

### Static Properties

| Property | Description |
| --- | --- |
| [Null](Playables.Playable.Null.md) | Returns an invalid Playable. |
