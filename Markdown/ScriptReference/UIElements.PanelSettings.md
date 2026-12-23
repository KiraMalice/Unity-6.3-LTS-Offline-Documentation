---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings.html"
source_sha256: 3b44aa8647267a1efb61591fde6d48aafa299a95aacbb4b99899fabfd87b2b2c
---

# PanelSettings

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

Defines a Panel Settings asset that instantiates a panel at runtime. The panel makes it possible for Unity to display
UXML-file based UI in the Game view.

The UIDocument component contains a reference to a PanelSettings object.
The PanelSettings contains the rendering settings for the UI, including the scale mode and the sort order.
Multiple UIDocument components can point to the same PanelSettings object, which optimizes performance when
using multiple UI screens in the same scene.
  
For more information on the different properties of the PanelSettings object, refer to [Panel Settings properties reference](../Manual/UIE-Runtime-Panel-Settings.md).

### Properties

| Property | Description |
| --- | --- |
| [bindingLogLevel](UIElements.PanelSettings-bindingLogLevel.md) | Sets the log level for bindings in panels using this PanelSettings asset. |
| [clearColor](UIElements.PanelSettings-clearColor.md) | Determines whether the color buffer is cleared before the panel is rendered. |
| [clearDepthStencil](UIElements.PanelSettings-clearDepthStencil.md) | Determines whether the depth/stencil buffer is cleared before the panel is rendered. |
| [colorClearValue](UIElements.PanelSettings-colorClearValue.md) | The color used to clear the color buffer. |
| [depthClearValue](UIElements.PanelSettings-depthClearValue.md) | The depth used to clear the depth/stencil buffer. |
| [dynamicAtlasSettings](UIElements.PanelSettings-dynamicAtlasSettings.md) | Settings of the dynamic atlas. |
| [fallbackDpi](UIElements.PanelSettings-fallbackDpi.md) | The DPI value that Unity uses when it cannot determine the screen DPI. |
| [forceGammaRendering](UIElements.PanelSettings-forceGammaRendering.md) | Forces the UI shader to output colors in the gamma color space. |
| [match](UIElements.PanelSettings-match.md) | Determines whether Unity uses width, height, or a mix of the two as a reference when it scales the panel area. |
| [referenceDpi](UIElements.PanelSettings-referenceDpi.md) | The DPI that the UI is designed for. |
| [referenceResolution](UIElements.PanelSettings-referenceResolution.md) | The resolution the UI is designed for. |
| [referenceSpritePixelsPerUnit](UIElements.PanelSettings-referenceSpritePixelsPerUnit.md) | Sprites have a Pixels Per Unit value that controls the pixel density of the sprite. For sprites that have the same Pixels Per Unit value as the Reference Pixels Per Unit value in the PanelSettings asset, the pixel density will be one to one. |
| [renderMode](UIElements.PanelSettings-renderMode.md) | Determines how the panel is rendered. Defaults to PanelRenderMode.ScreenSpaceOverlay. |
| [scale](UIElements.PanelSettings-scale.md) | A uniform scaling factor that Unity applies to elements in the panel before the panel transform. |
| [scaleMode](UIElements.PanelSettings-scaleMode.md) | Determines how elements in the panel scale when the screen size changes. |
| [screenMatchMode](UIElements.PanelSettings-screenMatchMode.md) | Specifies how to scale the panel area when the aspect ratio of the current resolution does not match the reference resolution. |
| [sortingOrder](UIElements.PanelSettings-sortingOrder.md) | When the Scene uses more than one panel, this value determines where this panel appears in the sorting order relative to other panels. |
| [targetDisplay](UIElements.PanelSettings-targetDisplay.md) | Set the display intended for the panel. |
| [targetTexture](UIElements.PanelSettings-targetTexture.md) | Specifies a Render Texture to render the panel's UI on. |
| [textSettings](UIElements.PanelSettings-textSettings.md) | Specifies a PanelTextSettings that will be used by every UI Document attached to the panel. |
| [textureSlotCount](UIElements.PanelSettings-textureSlotCount.md) | The maximum number of textures that UI Toolkit can bind to the shader at once. |
| [themeStyleSheet](UIElements.PanelSettings-themeStyleSheet.md) | Specifies a style sheet that Unity applies to every UI Document attached to the panel. |
| [vertexBudget](UIElements.PanelSettings-vertexBudget.md) | The expected number of vertices that will be used by this panel. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetPanelChangeReceiver](UIElements.PanelSettings.SetPanelChangeReceiver.md) | Sets a custom IPanelChangeReceiver in the panelChangeReceiver setter to receive every change event. This method is available only in development builds and the editor, as it is a debug feature to go along the profiling of an application. |
| [SetScreenToPanelSpaceFunction](UIElements.PanelSettings.SetScreenToPanelSpaceFunction.md) | Sets the function that handles the transformation from screen space to panel space. For overlay panels, this function returns the input value. |
| [SetScreenToPanelSpaceFunction3D](UIElements.PanelSettings.SetScreenToPanelSpaceFunction3D.md) | Sets the function that handles the transformation from screen space to panel space. For overlay panels, this function returns the input value. |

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
