---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector-stopped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector-stopped.html"
source_sha256: fa772adfa3fa81caddf8a1c75319234023ed53c2170deb4fafa86478a3fbfbec
---

# [PlayableDirector](Playables.PlayableDirector.md).stopped

## Declaration

```csharp

```

### Description

Event that is raised when a PlayableDirector component has stopped.

Add an event handler, to this event, to receive a notification when a PlayableDirector is stopped. The event handler also receives the PlayableDirector that is stopped.  
  
When using [PlayableBehaviour](Playables.PlayableBehaviour.md), this event is raised before [PlayableBehaviour.OnBehaviourPause](Playables.PlayableBehaviour.OnBehaviourPause.md) and [PlayableBehaviour.OnGraphStop](Playables.PlayableBehaviour.OnGraphStop.md).

```csharp
using UnityEngine;
using UnityEngine.Playables;

public class PlayableDirectorCallbackExample : MonoBehaviour
{
    public PlayableDirector director;

    void OnEnable()
    {
        director.stopped += OnPlayableDirectorStopped;
    }

    void OnPlayableDirectorStopped(PlayableDirector aDirector)
    {
        if (director == aDirector)
            Debug.Log("PlayableDirector named " + aDirector.name + " is now stopped.");
    }

    void OnDisable()
    {
        director.stopped -= OnPlayableDirectorStopped;
    }
}
```

Additional resources: [PlayableDirector.played](Playables.PlayableDirector-played.md), [PlayableDirector.paused](Playables.PlayableDirector-paused.md).
