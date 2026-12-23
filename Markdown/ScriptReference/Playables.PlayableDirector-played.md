---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector-played.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector-played.html"
source_sha256: 19a034441d986a89d619a553363f28a3a38c0f72a2343ef571baadc5ca53ac11
---

# [PlayableDirector](Playables.PlayableDirector.md).played

## Declaration

```csharp

```

### Description

Event that is raised when a PlayableDirector component has begun playing.

Add an event handler, to this event, to receive a notification when a PlayableDirector begins playing. The handler also receives the PlayableDirector that is playing.  
  
When using [PlayableBehaviour](Playables.PlayableBehaviour.md), this event is raised after [PlayableBehaviour.OnPlayableCreate](Playables.PlayableBehaviour.OnPlayableCreate.md) and before [PlayableBehaviour.OnGraphStart](Playables.PlayableBehaviour.OnGraphStart.md) and [PlayableBehaviour.OnBehaviourPlay](Playables.PlayableBehaviour.OnBehaviourPlay.md).  
  
This event will not be raised if the PlayableDirector is automatically played with [PlayableDirector.playOnAwake](Playables.PlayableDirector-playOnAwake.md).

```csharp
using UnityEngine;
using UnityEngine.Playables;

public class PlayableDirectorCallbackExample : MonoBehaviour
{
    public PlayableDirector director;

    void OnEnable()
    {
        director.played += OnPlayableDirectorPlayed;
    }

    void OnPlayableDirectorPlayed(PlayableDirector aDirector)
    {
        if (director == aDirector)
            Debug.Log("PlayableDirector named " + aDirector.name + " is now playing.");
    }

    void OnDisable()
    {
        director.played -= OnPlayableDirectorPlayed;
    }
}
```

Additional resources: [PlayableDirector.paused](Playables.PlayableDirector-paused.md), [PlayableDirector.stopped](Playables.PlayableDirector-stopped.md).
