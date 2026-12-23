---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.CrossFadeQueued.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.CrossFadeQueued.html"
source_sha256: d01c7bbaff18138031b056c8e3cf462f388e90d92fe5be33d30f026f113ec78a
---

# [Animation](Animation.md).CrossFadeQueued

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public AnimationState CrossFadeQueued(string animation,
float fadeLength = 0.3F,
QueueMode queue = QueueMode.CompleteOthers,
PlayMode mode = PlayMode.StopSameLayer);
```

### Description

Cross fades an animation after previous animations has finished playing.

For example you might play a specific sequence of animations after each other.  
  
The animation duplicates itself before playing thus you can fade between the same animation.
This can be used to overlay two same animations. For example you might have a sword swing animation.
The player slashes two times quickly after each other.
You could rewind the animation and play from the beginning but then you will get a jump in the animation.  
  
The following [queue modes](QueueMode.md) are available:   
If `queue` is [QueueMode.CompleteOthers](QueueMode.CompleteOthers.md) this animation will only start once all other animations have stopped playing.   
If `queue` is [QueueMode.PlayNow](QueueMode.PlayNow.md) this animation will start playing immediately on a duplicated animation state.  
  
After the animation has finished playing it will automatically clean itself up. Using the duplicated animation state after it has finished will result in an exception.
