---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector-paused.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector-paused.html"
source_sha256: 6f011e54b3ef7a7c8e8c839269d8585c005800e8f9a1c0ae5dc1de8b3000caa4
---

# [PlayableDirector](Playables.PlayableDirector.md).paused

## Declaration

```csharp

```

### Description

Event that is raised when a PlayableDirector component has paused.

Add an event handler, to this event, to receive a notification when a PlayableDirector is paused. The handler also receives the PlayableDirector that is paused.  
  
When using [PlayableBehaviour](Playables.PlayableBehaviour.md), this event is raised before [PlayableBehaviour.OnBehaviourPause](Playables.PlayableBehaviour.OnBehaviourPause.md).

```csharp
using UnityEngine;
using UnityEngine.Playables;

public class PlayableDirectorCallbackExample : MonoBehaviour
{
    public PlayableDirector director;
    void OnEnable()
    {
        director.paused += OnPlayableDirectorPaused;
    }

    void OnPlayableDirectorPaused(PlayableDirector aDirector)
    {
        if (director == aDirector)
            Debug.Log("PlayableDirector named " + aDirector.name + " is now paused.");
    }

    void OnDisable()
    {
        director.paused -= OnPlayableDirectorPaused;
    }
}
```

Additional resources: [PlayableDirector.played](Playables.PlayableDirector-played.md), [PlayableDirector.stopped](Playables.PlayableDirector-stopped.md).
