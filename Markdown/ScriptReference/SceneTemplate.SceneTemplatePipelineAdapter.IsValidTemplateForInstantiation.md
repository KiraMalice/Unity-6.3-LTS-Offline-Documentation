---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.IsValidTemplateForInstantiation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplatePipelineAdapter.IsValidTemplateForInstantiation.html"
source_sha256: d5d233aa7e3b29bb199193bc47102c54c983ceb00d2b74fd02589123d669c4f1
---

# [SceneTemplatePipelineAdapter](SceneTemplate.SceneTemplatePipelineAdapter.md).IsValidTemplateForInstantiation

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
