---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.html"
source_sha256: 26ca3dafb41c6a76ed72aa7d154d39f5c87a53feaf16607d64215660017d125b
---

# PlayableOutputExtensions

class in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Extensions for all the types that implements [IPlayableOutput](Playables.IPlayableOutput.md).

Extension methods are static methods that can be called as if they were instance methods on the extended type.

```csharp
using UnityEngine;
using UnityEngine.Playables;

public class ExamplePlayableBehaviour : PlayableBehaviour
{
    void Start()
    {
        PlayableGraph graph = PlayableGraph.Create();
        ScriptPlayableOutput scriptOutput = ScriptPlayableOutput.Create(graph, "MyOutput");

        // Calling method PlayableExtensions.SetWeight on ScriptPlayableOutput as if it was an instance method.
        scriptOutput.SetWeight(10);

        // The line above is the same as calling directly PlayableExtensions.SetDuration, but it is more compact and readable.
        PlayableOutputExtensions.SetWeight(scriptOutput, 10);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [AddNotificationReceiver](Playables.PlayableOutputExtensions.AddNotificationReceiver.md) | Registers a new receiver that listens for notifications. |
| [GetNotificationReceivers](Playables.PlayableOutputExtensions.GetNotificationReceivers.md) | Retrieves the list of notification receivers currently registered on the output. |
| [GetSourceOutputPort](Playables.PlayableOutputExtensions.GetSourceOutputPort.md) | Returns the source playable's output connection index. |
| [GetSourcePlayable](Playables.PlayableOutputExtensions.GetSourcePlayable.md) | Returns the source playable. |
| [GetUserData](Playables.PlayableOutputExtensions.GetUserData.md) | Returns the opaque user data. This is the same value as the last last argument of ProcessFrame. |
| [GetWeight](Playables.PlayableOutputExtensions.GetWeight.md) | Returns the weight of the connection from the PlayableOutput to the source playable. |
| [IsOutputNull](Playables.PlayableOutputExtensions.IsOutputNull.md) | Returns true if the PlayableOutput is null, false otherwise. |
| [IsOutputValid](Playables.PlayableOutputExtensions.IsOutputValid.md) |  |
| [PushNotification](Playables.PlayableOutputExtensions.PushNotification.md) | Queues a notification to be sent through the Playable system. |
| [RemoveNotificationReceiver](Playables.PlayableOutputExtensions.RemoveNotificationReceiver.md) | Unregisters a receiver on the output. |
| [SetReferenceObject](Playables.PlayableOutputExtensions.SetReferenceObject.md) | Sets the bound object to a new value. Used to associate an output to an object (Track asset in case of Timeline). |
| [SetSourcePlayable](Playables.PlayableOutputExtensions.SetSourcePlayable.md) | Sets which playable that computes the output and which sub-tree index. |
| [SetUserData](Playables.PlayableOutputExtensions.SetUserData.md) | Sets the opaque user data. This same data is passed as the last argument to ProcessFrame. |
| [SetWeight](Playables.PlayableOutputExtensions.SetWeight.md) | Sets the weight of the connection from the PlayableOutput to the source playable. |
