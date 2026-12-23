---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.BeforeTemplateInstantiation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.BeforeTemplateInstantiation.html"
source_sha256: ed6a68814eaef3ea518227eb54639025a217d3837986f09bf2fe6941d116e930
---

# [SceneTemplatePipelineAdapter](SceneTemplate.SceneTemplatePipelineAdapter.md).BeforeTemplateInstantiation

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
| sceneName | The path to the newly created Scene. If the template you instantiated does not have any cloneable dependencies, this can be empty. |

### Description

An event called before the Scene template is instantiated.
