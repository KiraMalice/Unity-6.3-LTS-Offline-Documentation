---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager-sceneManagerSetupRestored.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager-sceneManagerSetupRestored.html"
source_sha256: 8909fef8f1d6b684380253a51bb30621abd1bca47557efa29ee16b38c6c054e6
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).sceneManagerSetupRestored

## Declaration

```csharp

```

### Description

This can be useful to get notified when the SceneManager's scenes are replaced with a set of new scenes from calls to [RestoreSceneManagerSetup](SceneManagement.EditorSceneManager.RestoreSceneManagerSetup.md).  
  
Use the `scenes` argument to check what scenes has just been opened.  
  
Additional resources: [SceneManagerSetupRestoredCallback](SceneManagement.EditorSceneManager.SceneManagerSetupRestoredCallback.md).

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;

[InitializeOnLoad]
class CheckRestoredScenes
{
    static CheckRestoredScenes()
    {
        EditorSceneManager.sceneManagerSetupRestored += OnSceneManagerSetupRestored;
    }

    static void OnSceneManagerSetupRestored(Scene[] scenes)
    {
        Debug.Log("OnSceneManagerSetupRestored: restored " + scenes.Length);
    }
}
```
