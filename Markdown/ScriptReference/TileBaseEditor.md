---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TileBaseEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TileBaseEditor.html"
source_sha256: e156b99f62b4f2233b800070a7670aec611b6dddbfb02dc0a7a505732248e6a8
---

# TileBaseEditor

class in
UnityEditor

/

Inherits from:[Editor](Editor.md)

## Declaration

```csharp

```

### Description

Default editor for [TileBase](Tilemaps.TileBase.md) assets.

### Constructors

| Constructor | Description |
| --- | --- |
| [TileBaseEditor](TileBaseEditor-ctor.md) | Default editor for TileBase assets. |

### Public Methods

| Method | Description |
| --- | --- |
| [RenderStaticPreview](TileBaseEditor.RenderStaticPreview.md) | Creates a texture preview for rendering the TileBase asset preview. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hasUnsavedChanges](Editor-hasUnsavedChanges.md) | This property specifies whether the Editor prompts the user to save or discard unsaved changes before the Inspector gets rebuilt. |
| [saveChangesMessage](Editor-saveChangesMessage.md) | The message that displays to the user if they are prompted to save. |
| [serializedObject](Editor-serializedObject.md) | A SerializedObject representing the object or objects being inspected. |
| [target](Editor-target.md) | The object being inspected. |
| [targets](Editor-targets.md) | An array of all the object being inspected. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateInspectorGUI](Editor.CreateInspectorGUI.md) | Implement this method to make a custom UIElements inspector. |
| [CreatePreview](Editor.CreatePreview.md) | Implement this method to make a custom UIElements inspector preview. |
| [DiscardChanges](Editor.DiscardChanges.md) | Discards unsaved changes to the contents of the editor. |
| [DrawDefaultInspector](Editor.DrawDefaultInspector.md) | Draws the built-in Inspector. |
| [DrawHeader](Editor.DrawHeader.md) | Call this function to draw the header of the editor. |
| [DrawPreview](Editor.DrawPreview.md) | The first entry point for Preview Drawing. |
| [GetInfoString](Editor.GetInfoString.md) | Implement this method to show asset information on top of the asset preview. |
| [GetPreviewTitle](Editor.GetPreviewTitle.md) | Override this method if you want to change the label of the Preview area. |
| [HasPreviewGUI](Editor.HasPreviewGUI.md) | Override this method in subclasses if you implement OnPreviewGUI. |
| [OnInspectorGUI](Editor.OnInspectorGUI.md) | Implement this function to make a custom inspector. |
| [OnInteractivePreviewGUI](Editor.OnInteractivePreviewGUI.md) | Implement to create your own interactive custom preview. Interactive custom previews are used in the preview area of the inspector and the object selector. |
| [OnPreviewGUI](Editor.OnPreviewGUI.md) | Creates a custom preview for the preview area of the Inspector, the headers of the primary Editor, and the object selector.You must implement Editor.HasPreviewGUI for this method to be called. |
| [OnPreviewSettings](Editor.OnPreviewSettings.md) | Override this method if you want to show custom controls in the preview header. |
| [Repaint](Editor.Repaint.md) | Redraw any inspectors that shows this editor. |
| [RequiresConstantRepaint](Editor.RequiresConstantRepaint.md) | Checks if this editor requires constant repaints in its current state. |
| [SaveChanges](Editor.SaveChanges.md) | Performs a save action on the contents of the editor. |
| [UseDefaultMargins](Editor.UseDefaultMargins.md) | Override this method in subclasses to return false if you don't want default margins. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [ShouldHideOpenButton](Editor.ShouldHideOpenButton.md) | Returns the visibility setting of the "open" button in the Inspector. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateCachedEditor](Editor.CreateCachedEditor.md) | On return previousEditor is an editor for targetObject or targetObjects. The function either returns if the editor is already tracking the objects, or destroys the previous editor and creates a new one. |
| [CreateCachedEditorWithContext](Editor.CreateCachedEditorWithContext.md) | Creates a cached editor using a context object. |
| [CreateEditor](Editor.CreateEditor.md) | Make a custom editor for targetObject or targetObjects. |
| [CreateEditorWithContext](Editor.CreateEditorWithContext.md) | Make a custom editor for targetObject or targetObjects with a context object. |
| [DrawFoldoutInspector](Editor.DrawFoldoutInspector.md) | Draws the inspector GUI with a foldout header for target. |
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
| [HasFrameBounds](Editor.HasFrameBounds.md) | Validates whether custom bounds can be calculated for this Editor. |
| [OnGetFrameBounds](Editor.OnGetFrameBounds.md) | Gets custom bounds for the target of this editor. |
| [OnSceneGUI](Editor.OnSceneGUI.md) | Enables the Editor to handle an event in the Scene view. |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |

### Events

| Event | Description |
| --- | --- |
| [finishedDefaultHeaderGUI](Editor-finishedDefaultHeaderGUI.md) | An event raised while drawing the header of the Inspector window, after the default header items have been drawn. |
