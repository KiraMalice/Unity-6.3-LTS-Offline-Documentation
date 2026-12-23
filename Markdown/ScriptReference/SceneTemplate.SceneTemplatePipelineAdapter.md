---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.html"
source_sha256: d7989d96489dd3493d32e944976adddd60cfe8108f8df3fd6a6a7315105859d8
---

# SceneTemplatePipelineAdapter

class in
UnityEditor.SceneTemplate

  

Implements interfaces:[ISceneTemplatePipeline](SceneTemplate.ISceneTemplatePipeline.md)

## Declaration

```csharp

```

### Description

An adapter that implements all the functions of ISceneTemplatePipeline for easier usage. Use it to partially override a [ISceneTemplatePipeline](SceneTemplate.ISceneTemplatePipeline.md).

### Public Methods

| Method | Description |
| --- | --- |
| [AfterTemplateInstantiation](SceneTemplate.SceneTemplatePipelineAdapter.AfterTemplateInstantiation.md) | An event called after the Scene template is instantiated, and while the new Scene is still loaded. |
| [BeforeTemplateInstantiation](SceneTemplate.SceneTemplatePipelineAdapter.BeforeTemplateInstantiation.md) | An event called before the Scene template is instantiated. |
| [IsValidTemplateForInstantiation](SceneTemplate.SceneTemplatePipelineAdapter.IsValidTemplateForInstantiation.md) | An event called before the New Scene dialog is displayed to determine whether this template is available in the dialog. |
