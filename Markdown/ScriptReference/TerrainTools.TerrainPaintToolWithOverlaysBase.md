---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.html"
source_sha256: c2b4b2b0a9158e34e4bb1da7cc7b0f80d18ce911adc1db5ec73e201e5036d099
---

# TerrainPaintToolWithOverlaysBase

class in
UnityEditor.TerrainTools

/

Inherits from:[EditorTools.EditorTool](EditorTools.EditorTool.md)

## Declaration

```csharp

```

### Description

The abstract class that TerrainPaintToolWithOverlays inherits from.

Contains fields that can be overridden when you implement your own terrain painting tools to display in Terrain overlays. When you create custom Terrain Tools, they must inherit from the [TerrainPaintToolWithOverlays<T0>](TerrainTools.TerrainPaintToolWithOverlays_1.md) class rather than this class.

### Properties

| Property | Description |
| --- | --- |
| [Category](TerrainTools.TerrainPaintToolWithOverlaysBase.Category.md) | The TerrainCategory that the Terrain Tool belongs to. |
| [HasBrushAttributes](TerrainTools.TerrainPaintToolWithOverlaysBase.HasBrushAttributes.md) | True if the Terrain Tool has brush attributes, false otherwise. |
| [HasBrushMask](TerrainTools.TerrainPaintToolWithOverlaysBase.HasBrushMask.md) | True if Terrain Tool has brush masks, false otherwise. |
| [HasToolSettings](TerrainTools.TerrainPaintToolWithOverlaysBase.HasToolSettings.md) | True if Terrain Tool has custom settings, false otherwise. |
| [IconIndex](TerrainTools.TerrainPaintToolWithOverlaysBase.IconIndex.md) | The index at which you should place the Terrain Tool in the Terrain Tools overlay. |
| [OffIcon](TerrainTools.TerrainPaintToolWithOverlaysBase.OffIcon.md) | The icon displayed in the Terrain Tools overlay when the Terrain Tool isn't selected. |
| [OnIcon](TerrainTools.TerrainPaintToolWithOverlaysBase.OnIcon.md) | The icon displayed in the Terrain Tools overlay when the terrain tool is selected. |
| [Terrain](TerrainTools.TerrainPaintToolWithOverlaysBase.Terrain.md) | The last hit terrain or the last active instance of a terrain object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetDescription](TerrainTools.TerrainPaintToolWithOverlaysBase.GetDescription.md) | Description of the Terrain Tool. |
| [GetName](TerrainTools.TerrainPaintToolWithOverlaysBase.GetName.md) | Name of the Terrain Tool. |
| [OnActivated](TerrainTools.TerrainPaintToolWithOverlaysBase.OnActivated.md) | This function is called when the tool is activated. |
| [OnDisable](TerrainTools.TerrainPaintToolWithOverlaysBase.OnDisable.md) | Called when the tool is destroyed. |
| [OnEnable](TerrainTools.TerrainPaintToolWithOverlaysBase.OnEnable.md) | Called when the tool is created. |
| [OnEnterToolMode](TerrainTools.TerrainPaintToolWithOverlaysBase.OnEnterToolMode.md) | This function is called when the Terrain Tool is activated. |
| [OnExitToolMode](TerrainTools.TerrainPaintToolWithOverlaysBase.OnExitToolMode.md) | This function is called when the Terrain Tool becomes inactive. |
| [OnInspectorGUI](TerrainTools.TerrainPaintToolWithOverlaysBase.OnInspectorGUI.md) | Custom Terrain Tool OnInspectorGUI callback. |
| [OnPaint](TerrainTools.TerrainPaintToolWithOverlaysBase.OnPaint.md) | Custom Terrain Tool paint callback. |
| [OnRenderBrushPreview](TerrainTools.TerrainPaintToolWithOverlaysBase.OnRenderBrushPreview.md) | Use this method to implement custom tool preview and UI behavior that only renders while the mouse is within the SceneView bounds or while you're actively using this tool. |
| [OnSceneGUI](TerrainTools.TerrainPaintToolWithOverlaysBase.OnSceneGUI.md) | Custom Terrain Tool OnSceneGUI callback. |
| [OnToolGUI](TerrainTools.TerrainPaintToolWithOverlaysBase.OnToolGUI.md) | This method is used to implement the custom terrain editor paint tool. |
| [OnToolSettingsGUI](TerrainTools.TerrainPaintToolWithOverlaysBase.OnToolSettingsGUI.md) | Contains the IMGUI code for custom settings beyond the common settings. |
| [OnWillBeDeactivated](TerrainTools.TerrainPaintToolWithOverlaysBase.OnWillBeDeactivated.md) | Invoked before the terrain paint tool with overlays stops being the active tool. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gridSnapEnabled](EditorTools.EditorTool-gridSnapEnabled.md) | Use this property to allow the current EditorTool to enable or disable grid snapping. |
| [isHidden](EditorTools.EditorTool-isHidden.md) | Returns true if the custom editor tool is hidden. Returns false otherwise. The Editor doesn't display hidden tools in the Scene view's Tools overlay. |
| [target](EditorTools.EditorTool-target.md) | The object being inspected. |
| [targets](EditorTools.EditorTool-targets.md) | An array of the objects being inspected. |
| [toolbarIcon](EditorTools.EditorTool-toolbarIcon.md) | The icon and tooltip for this custom editor tool. If this function is not implemented, the toolbar displays the Inspector icon for the target type. If no target type is defined, the toolbar displays the Tool Mode icon. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsAvailable](EditorTools.EditorTool.IsAvailable.md) | Checks whether the custom editor tool is available based on the state of the editor. Unavailable tools are displayed as disabled in the Scene view's Tools overlay. |
| [PopulateMenu](EditorTools.EditorTool.PopulateMenu.md) | Adds menu items to Scene view context menu. |
| [SetHidden](EditorTools.EditorTool.SetHidden.md) | Set the hidden state of a custom editor tool. The Editor doesn't display hidden tools in the Scene view's Tools overlay. |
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
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
