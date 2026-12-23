---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.ISceneTemplatePipeline.AfterTemplateInstantiation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.ISceneTemplatePipeline.AfterTemplateInstantiation.html"
source_sha256: ca118471f7e5c956cb93fdb7ff042c62dadad1e3a546828ad872a117fe73df9c
---

# [ISceneTemplatePipeline](SceneTemplate.ISceneTemplatePipeline.md).AfterTemplateInstantiation

## Declaration

```csharp
public void AfterTemplateInstantiation(SceneTemplate.SceneTemplateAsset sceneTemplateAsset,
SceneManagement.Scene scene,
bool isAdditive,
string sceneName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplateAsset | The Scene template asset to instantiate. |
| scene | The newly created Scene. |
| isAdditive | When set to true, the new Scene is created in additive mode. |
| sceneName | The path to the newly created Scene. If the template you instantiated does not have any cloneable dependencies, this can be empty. |

### Description

An event called after the Scene template is instantiated, and while the new scene is still loaded.
