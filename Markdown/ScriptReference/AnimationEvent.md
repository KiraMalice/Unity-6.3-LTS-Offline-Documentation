---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationEvent.html"
source_sha256: a332db360616abf5acf7c37521b09890e30f9c54677eb0c910b7e1c2af02bcdb
---

# AnimationEvent

class in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

AnimationEvent lets you call a script function similar to SendMessage as part of playing back an animation.

Animation events support functions that take zero or one parameter.
The parameter can be a float, an int, a string, an object reference, or an AnimationEvent.

```csharp
// Animation Event example
// Small example that can be called on each specified frame.
// The code is executed once per animation loop.

using UnityEngine;
using System.Collections;

public class Example : MonoBehaviour
{
    public void PrintEvent()
    {
        Debug.Log("PrintEvent");
    }
}
```

A more detailed example below shows a more complex
way of creating an animation. In this script example the `Animator`
component is accessed and a `Clip` from it obtained. (This clip was
set up in the Animation window.) The clip lasts for 2 seconds. An
`AnimationEvent` is created, and has parameters set. The parameters include
the function `PrintEvent()` which will handle the event. The event is then
added to the clip. This all happens in `Start()`. Once the game has launched
the event is called after 1.3s and then repeats every 2s.

```csharp
// Add an Animation Event to a GameObject that has an Animator
using UnityEngine;
using System.Collections;

public class Example : MonoBehaviour
{
    public void Start()
    {
        // existing components on the GameObject
        AnimationClip clip;
        Animator anim;

        // new event created
        AnimationEvent evt;
        evt = new AnimationEvent();

        // put some parameters on the AnimationEvent
        //  - call the function called PrintEvent()
        //  - the animation on this object lasts 2 seconds
        //    and the new animation created here is
        //    set up to happen 1.3s into the animation
        evt.intParameter = 12345;
        evt.time = 1.3f;
        evt.functionName = "PrintEvent";

        // get the animation clip and add the AnimationEvent
        anim = GetComponent<Animator>();
        clip = anim.runtimeAnimatorController.animationClips[0];
        clip.AddEvent(evt);
    }

    // the function to be called as an event
    public void PrintEvent(int i)
    {
        print("PrintEvent: " + i + " called at: " + Time.time);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [animationState](AnimationEvent-animationState.md) | The animation state that fired this event (Read Only). |
| [animatorClipInfo](AnimationEvent-animatorClipInfo.md) | The animator clip info related to this event (Read Only). |
| [animatorStateInfo](AnimationEvent-animatorStateInfo.md) | The animator state info related to this event (Read Only). |
| [floatParameter](AnimationEvent-floatParameter.md) | Float parameter that is stored in the event and will be sent to the function. |
| [functionName](AnimationEvent-functionName.md) | The name of the function that will be called. |
| [intParameter](AnimationEvent-intParameter.md) | Int parameter that is stored in the event and will be sent to the function. |
| [isFiredByAnimator](AnimationEvent-isFiredByAnimator.md) | Returns true if this Animation event has been fired by an Animator component. |
| [isFiredByLegacy](AnimationEvent-isFiredByLegacy.md) | Returns true if this Animation event has been fired by an Animation component. |
| [messageOptions](AnimationEvent-messageOptions.md) | Function call options. |
| [objectReferenceParameter](AnimationEvent-objectReferenceParameter.md) | Object reference parameter that is stored in the event and will be sent to the function. |
| [stringParameter](AnimationEvent-stringParameter.md) | String parameter that is stored in the event and will be sent to the function. |
| [time](AnimationEvent-time.md) | The time at which the event will be fired off. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimationEvent](AnimationEvent-ctor.md) | Creates a new animation event. |
