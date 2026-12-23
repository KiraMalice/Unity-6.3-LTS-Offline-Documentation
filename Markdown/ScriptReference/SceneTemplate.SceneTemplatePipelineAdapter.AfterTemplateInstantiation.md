---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.AfterTemplateInstantiation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.AfterTemplateInstantiation.html"
source_sha256: 27c05aed9c7d79193401cde41391a83cb0676fa9ab992e1155f9e91532a88808
---

# [SceneTemplatePipelineAdapter](SceneTemplate.SceneTemplatePipelineAdapter.md).AfterTemplateInstantiation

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
| sceneTemplateAsset | The Scene template Asset to instantiate. |
| scene | The newly created Scene. |
| isAdditive | When set to true, the new Scene is created in additive mode. |
| sceneName | The path to the newly created Scene. If the template you instantiated does not have any cloneable dependencies, this can be empty. |

### Description

An event called after the Scene template is instantiated, and while the new Scene is still loaded.
