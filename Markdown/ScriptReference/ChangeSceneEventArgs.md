---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeSceneEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeSceneEventArgs.html"
source_sha256: 59db679ed010fd2489223f8833f4b87683373d24c509cb4974364f956811345f
---

# ChangeSceneEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that an open scene has been changed ("dirtied") without any more specific information available. This happens for example when [EditorSceneManager.MarkSceneDirty](SceneManagement.EditorSceneManager.MarkSceneDirty.md) is used.

### Properties

| Property | Description |
| --- | --- |
| [scene](ChangeSceneEventArgs-scene.md) | The Scene that was changed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeSceneEventArgs](ChangeSceneEventArgs-ctor.md) | Constructs a new instance. |
