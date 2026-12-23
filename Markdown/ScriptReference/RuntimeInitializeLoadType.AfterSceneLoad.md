---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeInitializeLoadType.AfterSceneLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeInitializeLoadType.AfterSceneLoad.html"
source_sha256: 662f23d1d9a009c7cb99dc3a2c996add3962835331d4a859165ac11484527d09
---

# [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md).AfterSceneLoad

## Declaration

```csharp

```

### Description

Callback invoked when the first scene's objects are loaded into memory and **after** Awake has been called.

At this point active objects can be found with UnityEngine.Object.FindObjectsByType. Before this point the first Scene's objects are considered inactive regardless of their serialized active state.  
  
For more info on ordering see [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md).
