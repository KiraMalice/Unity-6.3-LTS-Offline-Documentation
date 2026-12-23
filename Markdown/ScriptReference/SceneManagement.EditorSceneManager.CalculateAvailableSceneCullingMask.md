---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.CalculateAvailableSceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.CalculateAvailableSceneCullingMask.html"
source_sha256: 6e0672c551884fbe18051e09aa09cb1ee377b4913bdeda401252b9cbc67db287
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).CalculateAvailableSceneCullingMask

## Declaration

```csharp
public static ulong CalculateAvailableSceneCullingMask();
```

### Returns

**ulong**
The lowest unused bit of the union of all culling masks.

### Description

Go through all Scenes and find the smallest unused bit in the unition of all Scene culling masks.
