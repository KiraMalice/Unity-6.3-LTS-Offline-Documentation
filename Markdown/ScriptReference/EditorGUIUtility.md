---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.html"
source_sha256: b5d7dd5b2b7fff49f5e0f8dd74651d7aeaca2ee34a5dfc145547f42e08cfe4ed
---

# EditorGUIUtility

class in
UnityEditor

/

Inherits from:[GUIUtility](GUIUtility.md)

## Declaration

```csharp

```

### Description

Miscellaneous helper stuff for [EditorGUI](EditorGUI.md).

### Static Properties

| Property | Description |
| --- | --- |
| [currentViewWidth](EditorGUIUtility-currentViewWidth.md) | The width of the GUI area for the current EditorWindow or other view. This Property should only be accessed within an OnGUI call. |
| [editingTextField](EditorGUIUtility-editingTextField.md) | Is a text field currently editing text? |
| [fieldWidth](EditorGUIUtility-fieldWidth.md) | The minimum width in pixels reserved for the fields of Editor GUI controls. |
| [hierarchyMode](EditorGUIUtility-hierarchyMode.md) | Is the Editor GUI in hierarchy mode? |
| [isProSkin](EditorGUIUtility-isProSkin.md) | Is the user currently using the pro skin? (Read Only) |
| [labelWidth](EditorGUIUtility-labelWidth.md) | The width in pixels reserved for labels of Editor GUI controls. |
| [pixelsPerPoint](EditorGUIUtility-pixelsPerPoint.md) | The scale of GUI points relative to screen pixels for the current viewThis value is the number of screen pixels per point of interface space. For instance, 2.0 on retina displays. Note that the value may differ from one view to the next if the views are on monitors with different UI scales. |
| [singleLineHeight](EditorGUIUtility-singleLineHeight.md) | Get the height used for a single Editor control such as a one-line EditorGUI.TextField or EditorGUI.Popup. |
| [standardVerticalSpacing](EditorGUIUtility-standardVerticalSpacing.md) | Get the height used by default for vertical spacing between controls. |
| [systemCopyBuffer](EditorGUIUtility-systemCopyBuffer.md) | The system copy buffer. |
| [textFieldHasSelection](EditorGUIUtility-textFieldHasSelection.md) | True if a text field currently has focused and the text in it is selected. |
| [whiteTexture](EditorGUIUtility-whiteTexture.md) | Get a white texture. |
| [wideMode](EditorGUIUtility-wideMode.md) | Is the Editor GUI currently in wide mode? |

### Static Methods

| Method | Description |
| --- | --- |
| [AddCursorRect](EditorGUIUtility.AddCursorRect.md) | Add a custom mouse pointer to a control. |
| [CommandEvent](EditorGUIUtility.CommandEvent.md) | Creates an event that can be sent to another window. |
| [DrawColorSwatch](EditorGUIUtility.DrawColorSwatch.md) | Draw a color swatch. |
| [DrawCurveSwatch](EditorGUIUtility.DrawCurveSwatch.md) | Draw a curve swatch. |
| [DrawRegionSwatch](EditorGUIUtility.DrawRegionSwatch.md) | Draw swatch with a filled region between two SerializedProperty curves. |
| [FindTexture](EditorGUIUtility.FindTexture.md) | Gets a texture from its source filename. You can load an Editor texture resource by name or a texture from an asset path. |
| [GetBuiltinSkin](EditorGUIUtility.GetBuiltinSkin.md) | Get one of the built-in GUI skins, which can be the game view, inspector or Scene view skin as chosen by the parameter. |
| [GetFlowLayoutedRects](EditorGUIUtility.GetFlowLayoutedRects.md) | Layout list of string items left to right, top to bottom in the given area. |
| [GetIconForObject](EditorGUIUtility.GetIconForObject.md) | Gets the custom icon associated with an object. Only GameObjects and MonoScripts have associated custom icons. |
| [GetIconSize](EditorGUIUtility.GetIconSize.md) | Get the size that has been set using SetIconSize. |
| [GetMainWindowPosition](EditorGUIUtility.GetMainWindowPosition.md) | Gets the position of the main window of the Unity Editor. This is the top level Editor Window that contains all the other Editor views, such as the Project Browser, Hierarchy, and Console. |
| [GetObjectPickerControlID](EditorGUIUtility.GetObjectPickerControlID.md) | The controlID of the currently showing object picker. |
| [GetObjectPickerObject](EditorGUIUtility.GetObjectPickerObject.md) | The object currently selected in the object picker. |
| [HasObjectThumbnail](EditorGUIUtility.HasObjectThumbnail.md) | Does a given class have per-object thumbnails? |
| [IconContent](EditorGUIUtility.IconContent.md) | Fetch the GUIContent from the Unity builtin resources with the given name. |
| [IsDisplayReferencedByCameras](EditorGUIUtility.IsDisplayReferencedByCameras.md) | Check if any enabled camera can render to a particular display. |
| [Load](EditorGUIUtility.Load.md) | Load a built-in resource. |
| [LoadRequired](EditorGUIUtility.LoadRequired.md) | Load a required built-in resource. |
| [LookLikeControls](EditorGUIUtility.LookLikeControls.md) | Make all EditorGUI look like regular controls. |
| [ObjectContent](EditorGUIUtility.ObjectContent.md) | Return a GUIContent object with the name and icon of an Object. |
| [PingObject](EditorGUIUtility.PingObject.md) | Ping an object in the Scene like clicking it in an inspector. |
| [PixelsToPoints](EditorGUIUtility.PixelsToPoints.md) | Convert from pixel space to point space. |
| [PointsToPixels](EditorGUIUtility.PointsToPixels.md) | Convert from point space to pixel space. |
| [QueueGameViewInputEvent](EditorGUIUtility.QueueGameViewInputEvent.md) | Send an input event into the game. |
| [SetIconForObject](EditorGUIUtility.SetIconForObject.md) | Sets a custom icon to associate with a GameObject or MonoScript. The custom icon is displayed in the Scene view and the Inspector. |
| [SetIconSize](EditorGUIUtility.SetIconSize.md) | Set icons rendered as part of GUIContent to be rendered at a specific size. |
| [SetMainWindowPosition](EditorGUIUtility.SetMainWindowPosition.md) | Sets position of Unity Editor's main window. |
| [ShowObjectPicker](EditorGUIUtility.ShowObjectPicker.md) | Show the object picker from code. |
| [TrIconContent](EditorGUIUtility.TrIconContent.md) | Gets the GUIContent from Unity built-in resources with the given information or creates a GUIContent for a GUI element.The icon is loaded with a localized tooltip. Typically, the icon from `Assets/Editor Default Resources/Icons` is fetched using the icon name. Only the name of the icon, without the .png extension is needed. |
| [TrTextContent](EditorGUIUtility.TrTextContent.md) | Gets the GUIContent from the Unity built-in resources with the given key or creates a GUIContent for a GUI element.The text and the tooltip are localized and loaded with an icon.Typically, the icon from `Assets/Editor Default Resources/Icons` is fetched using the icon name. Only the name of the icon, without the .png extension is needed. |
| [TrTextContentWithIcon](EditorGUIUtility.TrTextContentWithIcon.md) | Gets the GUIContent from Unity built-in resources with the given information or creates a GUIContent for a GUI element.The text and the tooltip are localized and loaded with an icon.Typically, the icon from `Assets/Editor Default Resources/Icons` is fetched using the icon name. Only the name of the icon, without the .png extension is needed.If a message type is specified instead of an icon or an icon name, the GUIContent.image is the icon associated with that message type. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [hasModalWindow](GUIUtility-hasModalWindow.md) | A global property, which is true if a ModalWindow is being displayed, false otherwise. |
| [hotControl](GUIUtility-hotControl.md) | The controlID of the current hot control. |
| [keyboardControl](GUIUtility-keyboardControl.md) | The controlID of the control that has keyboard focus. |
| [systemCopyBuffer](GUIUtility-systemCopyBuffer.md) | Get access to the system-wide clipboard. |

### Static Methods

| Method | Description |
| --- | --- |
| [AlignRectToDevice](GUIUtility.AlignRectToDevice.md) | Align a local space rectangle to the pixel grid. |
| [ExitGUI](GUIUtility.ExitGUI.md) | Puts the GUI in a state that will prevent all subsequent immediate mode GUI functions from evaluating for the remainder of the GUI loop by throwing an ExitGUIException. |
| [GetControlID](GUIUtility.GetControlID.md) | Get a unique ID for a control. |
| [GetStateObject](GUIUtility.GetStateObject.md) | Get a state object from a controlID. |
| [GUIToScreenPoint](GUIUtility.GUIToScreenPoint.md) | Convert a point from GUI position to screen space. |
| [GUIToScreenRect](GUIUtility.GUIToScreenRect.md) | Convert a rect from GUI position to screen space. |
| [QueryStateObject](GUIUtility.QueryStateObject.md) | Get an existing state object from a controlID. |
| [RotateAroundPivot](GUIUtility.RotateAroundPivot.md) | Helper function to rotate the GUI around a point. |
| [ScaleAroundPivot](GUIUtility.ScaleAroundPivot.md) | Helper function to scale the GUI around a point. |
| [ScreenToGUIPoint](GUIUtility.ScreenToGUIPoint.md) | Convert a point from screen space to GUI position. |
| [ScreenToGUIRect](GUIUtility.ScreenToGUIRect.md) | Convert a rect from screen space to GUI position. |
