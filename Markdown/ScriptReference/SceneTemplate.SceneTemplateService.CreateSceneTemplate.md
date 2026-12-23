---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateService.CreateSceneTemplate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateService.CreateSceneTemplate.html"
source_sha256: 71f66d8a0558b0c48b73c723f95cf19707fbb4812a42e3037c1de91e44f87d4f
---

# [SceneTemplateService](SceneTemplate.SceneTemplateService.md).CreateSceneTemplate

## Declaration

```csharp
public static SceneTemplate.SceneTemplateAsset CreateSceneTemplate(string sceneTemplatePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplatePath | The path to the new Scene template asset. |

### Returns

**SceneTemplateAsset**
Returns a new Scene template Asset instance.

### Description

Creates a new Scene template at a specific path. The template is not bound to a Scene.
