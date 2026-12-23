---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabStage-openedFromInstanceObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabStage-openedFromInstanceObject.html"
source_sha256: 7ac0391fbf9f4afc8cb1aac584d90b8e8c02844ecb17f27f7bb0556a331cdbfd
---

# [PrefabStage](SceneManagement.PrefabStage.md).openedFromInstanceObject

## Declaration

```csharp
public GameObject openedFromInstanceObject;
```

### Description

A GameObject inside the Prefab instance that you opened Prefab Mode through.

If, to open Prefab Mode, you clicked the angled right arrow next to a Prefab instance root, this GameObject is that root. If you opened Prefab Mode via a keyboard shortcut, then this GameObject is the one you had selected when you used the keyboard shortcut. The GameObject is null if you did not open the Prefab Stage via a Prefab instance.
