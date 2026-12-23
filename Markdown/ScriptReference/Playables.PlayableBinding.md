---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBinding.html"
source_sha256: 9b1a2ff6c3bea587264aeccf47955d0adcfe4037a62922ece4f3c39c62feef81
---

# PlayableBinding

struct in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Struct that holds information regarding an output of a PlayableAsset.

PlayableAssets specify the type of outputs it supports using PlayableBindings.  
  
Do not create PlayableBinding objects directly. Use the provided built-in methods to create the corresponding [PlayableOutput](Playables.PlayableOutput.md). For example, to create a PlayableBinding for an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md), use [AnimationPlayableBinding.Create](Animations.AnimationPlayableBinding.Create.md). To create a PlayableBinding for a [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md), use [ScriptPlayableBinding.Create](Playables.ScriptPlayableBinding.Create.md).

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultDuration](Playables.PlayableBinding.DefaultDuration.md) | The default duration used when a PlayableOutput has no fixed duration. |
| [None](Playables.PlayableBinding.None.md) | A constant to represent a PlayableAsset has no bindings. |

### Properties

| Property | Description |
| --- | --- |
| [outputTargetType](Playables.PlayableBinding-outputTargetType.md) | The type of target required by the PlayableOutput for this PlayableBinding. |
| [sourceObject](Playables.PlayableBinding-sourceObject.md) | A reference to a UnityEngine.Object that acts a key for this binding. |
| [streamName](Playables.PlayableBinding-streamName.md) | The name of the output or input stream. |
