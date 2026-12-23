---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayModeStateChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayModeStateChange.html"
source_sha256: 31c7f4bb634e876eff3bd080c71775d483240bdbaff87fb997c650cc9e792d73
---

# PlayModeStateChange

enumeration

## Declaration

```csharp

```

### Description

Enumeration specifying a change in the Editor's play mode state.  
  
Additional resources: [PauseState](PauseState.md), [EditorApplication.playModeStateChanged](EditorApplication-playModeStateChanged.md), [EditorApplication.isPlaying](EditorApplication-isPlaying.md).

### Properties

| Property | Description |
| --- | --- |
| [EnteredEditMode](PlayModeStateChange.EnteredEditMode.md) | Occurs during the next update of the Editor application if it is in edit mode and was previously in play mode. |
| [ExitingEditMode](PlayModeStateChange.ExitingEditMode.md) | Occurs when exiting edit mode, before the Editor is in play mode. |
| [EnteredPlayMode](PlayModeStateChange.EnteredPlayMode.md) | Occurs during the next update of the Editor application if it is in play mode and was previously in edit mode. |
| [ExitingPlayMode](PlayModeStateChange.ExitingPlayMode.md) | Occurs when exiting play mode, before the Editor is in edit mode. |
