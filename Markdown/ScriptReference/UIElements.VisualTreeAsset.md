---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualTreeAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualTreeAsset.html"
source_sha256: 1e944cf21d8531bf2661a38047aa3389394e9215f540b88ac9b3d1fc58811658
---

# VisualTreeAsset

class in
UnityEngine.UIElements

/

Inherits from:[ScriptableObject](ScriptableObject.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

An instance of this class holds a tree of `VisualElementAsset's`, created from a UXML file. Each node in the file corresponds to a `VisualElementAsset`. You can clone a `VisualTreeAsset` to create a tree of `VisualElement's`.  
  
 **Note**: You can't generate a `VisualTreeAsset` from raw UXML at runtime.

The following example loads a VisualTreeAsset from a UXML file in a custom Editor script.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class VisualTreeAssetExample : EditorWindow
{
    [MenuItem("Window/VisualTreeAssetExample")]
    public static void ShowWindow()
    {
        var window = GetWindow<VisualTreeAssetExample>();
        window.titleContent = new GUIContent("VisualTreeAssetExample");
    }

    public void CreateGUI()
    {
        // Load the UXML asset
        var visualTree = AssetDatabase.LoadAssetAtPath<VisualTreeAsset>("Assets/Editor/MyCustomEditor.uxml");
        if (visualTree != null)
        {
            // Clone the UXML and add it to the root VisualElement
            VisualElement root = visualTree.CloneTree();
            rootVisualElement.Add(root);
        }
        else
        {
            Debug.LogError("UXML file not found at specified path.");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [contentHash](UIElements.VisualTreeAsset-contentHash.md) | A hash value computed from the template content. |
| [importedWithErrors](UIElements.VisualTreeAsset-importedWithErrors.md) | Whether there were errors encountered while importing the UXML File |
| [importedWithWarnings](UIElements.VisualTreeAsset-importedWithWarnings.md) | Whether there were warnings encountered while importing the UXML File |
| [stylesheets](UIElements.VisualTreeAsset-stylesheets.md) | The stylesheets used by this VisualTreeAsset. |
| [templateDependencies](UIElements.VisualTreeAsset-templateDependencies.md) | The UXML templates used by this VisualTreeAsset. |

### Public Methods

| Method | Description |
| --- | --- |
| [CloneTree](UIElements.VisualTreeAsset.CloneTree.md) | Build a tree of VisualElements from the asset. |
| [Instantiate](UIElements.VisualTreeAsset.Instantiate.md) | Build a tree of VisualElements from the asset. |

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
