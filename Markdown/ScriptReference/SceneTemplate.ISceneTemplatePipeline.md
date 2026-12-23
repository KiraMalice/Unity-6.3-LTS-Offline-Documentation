---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.ISceneTemplatePipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.ISceneTemplatePipeline.html"
source_sha256: 5c9036fb1be0c586beaea77d2a96961e115b4b2cc418928cc7c8e7b7e773cc0e
---

# ISceneTemplatePipeline

interface in
UnityEditor.SceneTemplate

## Declaration

```csharp

```

### Description

Derive from this interface to package a custom code sequence when a Scene template is instantiated. ISceneTemplatePipeline is instantiated once when a template is instantiated, and is notified multiple times during the instantiation sequence.

```csharp
using UnityEngine.SceneManagement;
using UnityEditor.SceneTemplate;

public class MySceneTemplatePipeline : ISceneTemplatePipeline
{
    public virtual bool IsValidTemplateForInstantiation(SceneTemplateAsset sceneTemplateAsset)
    {
        // Check if the scene template is valid for this project.
        return true;
    }

    public virtual void BeforeTemplateInstantiation(SceneTemplateAsset sceneTemplateAsset, bool isAdditive, string sceneName)
    {
        // Do some work before instantiating the new scene based on the template.
        UnityEngine.Debug.Log($"BeforeTemplateInstantiation {sceneTemplateAsset.name} isAdditive: {isAdditive} sceneName: {sceneName}");
    }

    public virtual void AfterTemplateInstantiation(SceneTemplateAsset sceneTemplateAsset, Scene scene, bool isAdditive, string sceneName)
    {
        // Do some work after instantiating the new scene.
        UnityEngine.Debug.Log($"AfterTemplateInstantiation {sceneTemplateAsset.name} scene: {scene} isAdditive: {isAdditive} sceneName: {sceneName}");
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [AfterTemplateInstantiation](SceneTemplate.ISceneTemplatePipeline.AfterTemplateInstantiation.md) | An event called after the Scene template is instantiated, and while the new scene is still loaded. |
| [BeforeTemplateInstantiation](SceneTemplate.ISceneTemplatePipeline.BeforeTemplateInstantiation.md) | An event called before the Scene template is instantiated. |
| [IsValidTemplateForInstantiation](SceneTemplate.ISceneTemplatePipeline.IsValidTemplateForInstantiation.md) | An event called before the New Scene dialog is displayed to determine whether this template is available in the dialog. |
