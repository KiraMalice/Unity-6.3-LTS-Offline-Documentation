---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateService.NewTemplateInstantiating.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateService.NewTemplateInstantiating.html"
source_sha256: 7c9e1f9f3553472e30b2f4b5667e9bb0e4fa68b9eb8a9bf4725f81f3a6bd62f5
---

# [SceneTemplateService](SceneTemplate.SceneTemplateService.md).NewTemplateInstantiating

## Declaration

```csharp
public delegate void NewTemplateInstantiating(SceneTemplate.SceneTemplateAsset sceneTemplateAsset,
string newSceneOutputPath,
bool additiveLoad);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneTemplateAsset | The Scene template to instantiate. |
| newSceneOutputPath | The output path for the new Scene. This can be empty if the scene is created in memory. |
| additiveLoad | Specifies whether to instantiate the Scene template in additive mode. |

### Description

An event called before a Scene template is instantiated.
