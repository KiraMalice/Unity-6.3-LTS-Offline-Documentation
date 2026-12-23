---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayModeStateChange.EnteredPlayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayModeStateChange.EnteredPlayMode.html"
source_sha256: 086617ab45b04df8e7bfdd8298c1b037c1bbf8b25a769f14c5b93014322c52dc
---

# [PlayModeStateChange](PlayModeStateChange.md).EnteredPlayMode

## Declaration

```csharp

```

### Description

Occurs during the next update of the Editor application if it is in play mode and was previously in edit mode.

In this condition both [EditorApplication.isPlaying](EditorApplication-isPlaying.md) and [EditorApplication.isPlayingOrWillChangePlaymode](EditorApplication-isPlayingOrWillChangePlaymode.md) are `true`.  
  
Because this event is synchronized with the editor application's update loop, it may occur after the game's update loop has already executed one or more times.
