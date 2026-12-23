---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateService.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateService.html"
source_sha256: 98d8155a5825bfcce1a7d8cd5f26c8ee355217baca9a82bb05e665f4fd940c9c
---

# SceneTemplateService

class in
UnityEditor.SceneTemplate

## Declaration

```csharp

```

### Description

A utility class that manages [SceneTemplateAsset](SceneTemplate.SceneTemplateAsset.md) instantiation.

### Static Methods

| Method | Description |
| --- | --- |
| [CreateSceneTemplate](SceneTemplate.SceneTemplateService.CreateSceneTemplate.md) | Creates a new Scene template at a specific path. The template is not bound to a Scene. |
| [CreateTemplateFromScene](SceneTemplate.SceneTemplateService.CreateTemplateFromScene.md) | Creates a new Scene template bound to a specific Scene. All of the template Scene's dependencies are extracted and set to be referenced. |
| [Instantiate](SceneTemplate.SceneTemplateService.Instantiate.md) | Instantiates a new Scene from a template. |

### Events

| Event | Description |
| --- | --- |
| [newSceneTemplateInstantiated](SceneTemplate.SceneTemplateService-newSceneTemplateInstantiated.md) | Events fired after a Scene template is instantiated. |
| [newSceneTemplateInstantiating](SceneTemplate.SceneTemplateService-newSceneTemplateInstantiating.md) | Events fired before a Scene template is instantiated. |

### Delegates

| Delegate | Description |
| --- | --- |
| [NewTemplateInstantiated](SceneTemplate.SceneTemplateService.NewTemplateInstantiated.md) | An event called after a Scene template is instantiated. |
| [NewTemplateInstantiating](SceneTemplate.SceneTemplateService.NewTemplateInstantiating.md) | An event called before a Scene template is instantiated. |
