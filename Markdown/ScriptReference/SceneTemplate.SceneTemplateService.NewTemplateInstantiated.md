---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateService.NewTemplateInstantiated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateService.NewTemplateInstantiated.html"
source_sha256: b9b53652bc725f39bd580147402794b03f02b04167017507f1b115a7c362dea5
---

# [SceneTemplateService](SceneTemplate.SceneTemplateService.md).NewTemplateInstantiated

## Declaration

```csharp
public delegate void NewTemplateInstantiated(SceneTemplate.SceneTemplateAsset sceneTemplateAsset,
SceneManagement.Scene scene,
SceneAsset sceneAsset,
bool additiveLoad);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplateAsset | The Scene template that was instantiated. |
| scene | The template Scene that was instantiated. |
| sceneAsset | The new Scene Asset created by instantiating the Scene template. |
| additiveLoad | Specifies whether the template was instantiated in additive mode. |

### Description

An event called after a Scene template is instantiated.
