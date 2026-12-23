---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-isPlayingOrWillChangePlaymode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-isPlayingOrWillChangePlaymode.html"
source_sha256: c14cda0119977a8bdf77b86d8a9899cd7f51d52f30c178b41bd9e3966096c3e3
---

# [EditorApplication](EditorApplication.md).isPlayingOrWillChangePlaymode

## Declaration

```csharp
public static bool isPlayingOrWillChangePlaymode;
```

### Description

Editor application state which is true only when the Editor is currently in or about to enter Play mode. (Read Only)

The value is `true` when the Editor is either in Play mode or will enter Play mode after finishing in-progress tasks such as compiling scripts. The value is `false` when the Editor is not in Play mode or will exit Play mode after finishing in-progress tasks.  
  
**Note**: Despite its name, `isPlayingOrWillChangePlaymode` is not `true` every time the Play mode state will change, but specifically when it will change from Edit mode to Play mode. Subscribe to [EditorApplication.playModeStateChanged](EditorApplication-playModeStateChanged.md) to capture different changes in Play mode state, including exit from Play mode.  
  
Additional resources: [isPlaying](EditorApplication-isPlaying.md), [isCompiling](EditorApplication-isCompiling.md).
