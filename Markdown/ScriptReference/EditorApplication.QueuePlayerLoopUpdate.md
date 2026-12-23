---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.QueuePlayerLoopUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.QueuePlayerLoopUpdate.html"
source_sha256: 708550db2f8415f30ad8df7c520eb93ea68d7a2aedc0471af1999d89363a3b3b
---

# [EditorApplication](EditorApplication.md).QueuePlayerLoopUpdate

## Declaration

```csharp
public static void QueuePlayerLoopUpdate();
```

### Description

Normally, a player loop update will occur in the editor when the Scene has been modified. This method allows you to queue a player loop update regardless of whether the Scene has been modified.

When the Scene is modified it forces a repaint of any window that has [autoRepaintOnSceneChange](EditorWindow-autoRepaintOnSceneChange.md) set to true. Additionally, the player loop will run and consequently update any scripts that are marked with [ExecuteInEditMode](ExecuteInEditMode.md) or MonoBehaviours that have [runInEditMode](MonoBehaviour-runInEditMode.md) set to true.  
  
Sometimes you may want more consistent updates even when the Scene has not been modified, so you can call this method to queue an update.  
  
Additional resources: [ExecuteInEditMode](ExecuteInEditMode.md), [MonoBehaviour.runInEditMode](MonoBehaviour-runInEditMode.md), [EditorWindow.autoRepaintOnSceneChange](EditorWindow-autoRepaintOnSceneChange.md).
