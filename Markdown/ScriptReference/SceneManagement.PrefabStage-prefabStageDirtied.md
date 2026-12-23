---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabStage-prefabStageDirtied.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabStage-prefabStageDirtied.html"
source_sha256: 46cbebae0c0adc96f01ec4de71f82d60739d9c42f0c968c06f1f1dc8fd5dec08
---

# [PrefabStage](SceneManagement.PrefabStage.md).prefabStageDirtied

## Declaration

```csharp

```

### Description

Callback that's invoked whenever a Prefab stage changes from unmodified to modified.

Note that every Save of the prefab stage marks it unmodified, and the next user modification of the prefab will invoke the callback again.
This also applies to Auto-Save functionality.
