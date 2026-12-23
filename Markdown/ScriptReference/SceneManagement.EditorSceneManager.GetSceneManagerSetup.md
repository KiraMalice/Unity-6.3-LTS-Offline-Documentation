---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.GetSceneManagerSetup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.GetSceneManagerSetup.html"
source_sha256: 7000a06cac60b740ce0aef8698303b97fcb1e32ab8fcbc4ee6b81c1043e9eee1
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).GetSceneManagerSetup

## Declaration

```csharp
public static SceneSetup[] GetSceneManagerSetup();
```

### Returns

**SceneSetup[]**
An array of SceneSetup classes - one item for each Scene.

### Description

Returns the current setup of the SceneManager.

The returned array contains SceneSetup instances, one for each Scene. These indicate the active state, loaded state, and path of each of the current Scenes in the SceneManager.  
  
Additional resources: [SceneSetup](SceneManagement.SceneSetup.md).
