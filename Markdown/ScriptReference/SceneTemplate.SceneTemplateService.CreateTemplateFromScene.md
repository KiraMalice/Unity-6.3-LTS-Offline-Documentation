---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateService.CreateTemplateFromScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateService.CreateTemplateFromScene.html"
source_sha256: 8ef47e5f81af75a16b562e2fda5b23e3315ab98e9342d670d174051bf31b700d
---

# [SceneTemplateService](SceneTemplate.SceneTemplateService.md).CreateTemplateFromScene

## Declaration

```csharp
public static SceneTemplate.SceneTemplateAsset CreateTemplateFromScene(SceneAsset sourceSceneAsset,
string sceneTemplatePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceSceneAsset | The Scene Asset that serves as the template. |
| sceneTemplatePath | The path to the new Scene template asset. |

### Returns

**SceneTemplateAsset**
A new Scene template Asset instance.

### Description

Creates a new Scene template bound to a specific Scene. All of the template Scene's dependencies are extracted and set to be referenced.
