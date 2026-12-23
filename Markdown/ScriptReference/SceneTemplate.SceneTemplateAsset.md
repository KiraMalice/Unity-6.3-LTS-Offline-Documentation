---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneTemplate.SceneTemplateAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneTemplate.SceneTemplateAsset.html"
source_sha256: 220bab5f2b6705d8202343971095649a979ef94a3991fecbc0683f1e3c74681d
---

# SceneTemplateAsset

class in
UnityEditor.SceneTemplate

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

An Asset that stores everything required to instantiate a new Scene from a templated Scene.

### Properties

| Property | Description |
| --- | --- |
| [addToDefaults](SceneTemplate.SceneTemplateAsset-addToDefaults.md) | Use this field to add this template to the list of default templates in the New scene dialog. |
| [badge](SceneTemplate.SceneTemplateAsset-badge.md) | The Scene template's badge. |
| [dependencies](SceneTemplate.SceneTemplateAsset-dependencies.md) | Lists Scene dependencies, and specifies whether to clone or reference each one. |
| [description](SceneTemplate.SceneTemplateAsset-description.md) | A description of the Scene template. This description can be long. In the Unity editor, it appears on multiple lines. |
| [isValid](SceneTemplate.SceneTemplateAsset-isValid.md) | Specifies whether the Scene template is valid. Invalid templates do not appear in the New Scene dialog. |
| [preview](SceneTemplate.SceneTemplateAsset-preview.md) | The Scene template's preview image or icon. |
| [templateName](SceneTemplate.SceneTemplateAsset-templateName.md) | A user-defined name for the Scene template Asset. By default, this is the template's file name. |
| [templatePipeline](SceneTemplate.SceneTemplateAsset-templatePipeline.md) | A script that derives from ISceneTemplatePipeline. It allows you to execute custom code when a template is instantiated. |
| [templateScene](SceneTemplate.SceneTemplateAsset-templateScene.md) | The Scene that is copied when the Scene template is instantiated. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
