---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin.html"
source_sha256: eeb14c90b19e7bd398dd0231cd7339b801650b21fc712a382ef3ba4241676317
---

# GUISkin

class in
UnityEngine

/

Inherits from:[ScriptableObject](ScriptableObject.md)

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp

```

### Description

Defines how GUI looks and behaves.

GUISkin contains GUI settings and a collection of [GUIStyle](GUIStyle.md) objects that together specify GUI skin.  
  
Active GUI skin is get and set through [GUI.skin](GUI-skin.md).

### Properties

| Property | Description |
| --- | --- |
| [box](GUISkin-box.md) | Style used by default for GUI.Box controls. |
| [button](GUISkin-button.md) | Style used by default for GUI.Button controls. |
| [customStyles](GUISkin-customStyles.md) | Array of GUI styles for specific needs. |
| [font](GUISkin-font.md) | The default font to use for all styles. |
| [GUISkin](GUISkin-current.md) | Make this the current skin used by the GUI. |
| [horizontalScrollbar](GUISkin-horizontalScrollbar.md) | Style used by default for the background part of GUI.HorizontalScrollbar controls. |
| [horizontalScrollbarLeftButton](GUISkin-horizontalScrollbarLeftButton.md) | Style used by default for the left button on GUI.HorizontalScrollbar controls. |
| [horizontalScrollbarRightButton](GUISkin-horizontalScrollbarRightButton.md) | Style used by default for the right button on GUI.HorizontalScrollbar controls. |
| [horizontalScrollbarThumb](GUISkin-horizontalScrollbarThumb.md) | Style used by default for the thumb that is dragged in GUI.HorizontalScrollbar controls. |
| [horizontalSlider](GUISkin-horizontalSlider.md) | Style used by default for the background part of GUI.HorizontalSlider controls. |
| [horizontalSliderThumb](GUISkin-horizontalSliderThumb.md) | Style used by default for the thumb that is dragged in GUI.HorizontalSlider controls. |
| [label](GUISkin-label.md) | Style used by default for GUI.Label controls. |
| [scrollView](GUISkin-scrollView.md) | Style used by default for the background of ScrollView controls (see GUI.BeginScrollView). |
| [settings](GUISkin-settings.md) | Generic settings for how controls should behave with this skin. |
| [textArea](GUISkin-textArea.md) | Style used by default for GUI.TextArea controls. |
| [textField](GUISkin-textField.md) | Style used by default for GUI.TextField controls. |
| [toggle](GUISkin-toggle.md) | Style used by default for GUI.Toggle controls. |
| [verticalScrollbar](GUISkin-verticalScrollbar.md) | Style used by default for the background part of GUI.VerticalScrollbar controls. |
| [verticalScrollbarDownButton](GUISkin-verticalScrollbarDownButton.md) | Style used by default for the down button on GUI.VerticalScrollbar controls. |
| [verticalScrollbarThumb](GUISkin-verticalScrollbarThumb.md) | Style used by default for the thumb that is dragged in GUI.VerticalScrollbar controls. |
| [verticalScrollbarUpButton](GUISkin-verticalScrollbarUpButton.md) | Style used by default for the up button on GUI.VerticalScrollbar controls. |
| [verticalSlider](GUISkin-verticalSlider.md) | Style used by default for the background part of GUI.VerticalSlider controls. |
| [verticalSliderThumb](GUISkin-verticalSliderThumb.md) | Style used by default for the thumb that is dragged in GUI.VerticalSlider controls. |
| [window](GUISkin-window.md) | Style used by default for Window controls (Additional resources: GUI.Window). |

### Public Methods

| Method | Description |
| --- | --- |
| [FindStyle](GUISkin.FindStyle.md) | Try to search for a GUIStyle. This functions returns NULL and does not give an error. |
| [GetStyle](GUISkin.GetStyle.md) | Get a named GUIStyle. |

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
