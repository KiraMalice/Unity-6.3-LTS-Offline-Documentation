---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.ISceneTemplatePipeline.IsValidTemplateForInstantiation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.ISceneTemplatePipeline.IsValidTemplateForInstantiation.html"
source_sha256: 178ac7c946ff6d0d9096258a0be35822b0e1eb3cf24c4ee1351069cbb02aad0d
---

# [ISceneTemplatePipeline](SceneTemplate.ISceneTemplatePipeline.md).IsValidTemplateForInstantiation

## Declaration

```csharp
public bool IsValidTemplateForInstantiation(SceneTemplate.SceneTemplateAsset sceneTemplateAsset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplateAsset | A Scene Template asset that is available in New Scene dialog. |

### Returns

**bool**
True if the Scene template can be instantiated. False otherwise.

### Description

An event called before the New Scene dialog is displayed to determine whether this template is available in the dialog.
