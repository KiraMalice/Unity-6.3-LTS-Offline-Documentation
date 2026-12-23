---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.PlayQueued.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.PlayQueued.html"
source_sha256: 3e912340afa5eab66c274dc0782b5cf99e3eab850a6e85fdda59d4e9e120de95
---

# [Animation](Animation.md).PlayQueued

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public AnimationState PlayQueued(string animation,
QueueMode queue = QueueMode.CompleteOthers,
PlayMode mode = PlayMode.StopSameLayer);
```

### Description

Plays an animation after previous animations has finished playing.

For example you might play a specific sequence of animations after each other.  
  
The animation state duplicates itself before playing thus you can fade between the same animation.
This can be used to overlay two same animations. For example you might have a sword swing animation.
The player slashes two times quickly after each other.
You could rewind the animation and play from the beginning but then you will get a jump in the animation.  
  
The following [queue modes](QueueMode.md) are available:   
If `queue` is [QueueMode.CompleteOthers](QueueMode.CompleteOthers.md) this animation will only start once all other animations have stopped playing.   
If `queue` is [QueueMode.PlayNow](QueueMode.PlayNow.md) this animation will start playing immediately on a duplicated animation state.  
  
After the animation has finished playing it will automatically clean itself up. Using the duplicated animation state after it has finished will result in an exception.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Animation anim = GetComponent<Animation>();

        //Queues each of these animations to be played one after the other
        anim.PlayQueued("CubeBob", QueueMode.CompleteOthers);
        anim.PlayQueued("CubeFlip", QueueMode.CompleteOthers);
        anim.PlayQueued("CubeShuffle", QueueMode.CompleteOthers);
    }
}
```
