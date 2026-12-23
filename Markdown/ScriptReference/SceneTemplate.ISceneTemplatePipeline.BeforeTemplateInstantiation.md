---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.ISceneTemplatePipeline.BeforeTemplateInstantiation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.ISceneTemplatePipeline.BeforeTemplateInstantiation.html"
source_sha256: 2c6844b756c0d45b452040f84899786b65617d0208bbc6c5acca9006fa424884
---

# [ISceneTemplatePipeline](SceneTemplate.ISceneTemplatePipeline.md).BeforeTemplateInstantiation

## Declaration

```csharp
public void BeforeTemplateInstantiation(SceneTemplate.SceneTemplateAsset sceneTemplateAsset,
bool isAdditive,
string sceneName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplateAsset | The Scene template Asset to instantiate. |
| isAdditive | When set to true, the new Scene is created in additive mode. |
| sceneName | The path to the newly created Scene. If the temlate you instantiated does not have any cloneable dependencies, this can be empty. |

### Description

An event called before the Scene template is instantiated.
