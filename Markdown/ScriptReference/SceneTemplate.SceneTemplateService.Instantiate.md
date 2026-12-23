---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateService.Instantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateService.Instantiate.html"
source_sha256: d0e181c0b15016e9db478f0d0d1cc61b7e96010841c2c9e7d4ed8a3b730e54f0
---

# [SceneTemplateService](SceneTemplate.SceneTemplateService.md).Instantiate

## Declaration

```csharp
public static SceneTemplate.InstantiationResult Instantiate(SceneTemplate.SceneTemplateAsset sceneTemplate,
bool loadAdditively,
string newSceneOutputPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplate | A Scene template Asset that contains the information required to instantiate the Scene. |
| loadAdditively | Specifies whether the new Scene is created additively in the currently loaded Scene. |
| newSceneOutputPath | The path to the new Scene created from the template. This is set only when the [SceneTemplateAsset](SceneTemplate.SceneTemplateAsset.md) has cloneable dependencies, because in that case, the new Scene must be be saved on disk. |

### Returns

**InstantiationResult**
The new [Scene](SceneManagement.Scene.md) and its [SceneTemplateAsset](SceneTemplate.SceneTemplateAsset.md) counterpart.

### Description

Instantiates a new Scene from a template.
