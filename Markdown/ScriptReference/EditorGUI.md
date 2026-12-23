---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.html"
source_sha256: 5f2305d0571f7fdb1205f4b82be367c36a647aa8ee85b94de781c058d15cef56
---

# EditorGUI

class in
UnityEditor

## Declaration

```csharp

```

### Description

These work pretty much like the normal GUI functions - and also have matching implementations in [EditorGUILayout](EditorGUILayout.md).

### Static Properties

| Property | Description |
| --- | --- |
| [actionKey](EditorGUI-actionKey.md) | Is the platform-dependent "action" modifier key held down? (Read Only) |
| [indentLevel](EditorGUI-indentLevel.md) | The indent level of the field labels. |
| [showMixedValue](EditorGUI-showMixedValue.md) | Makes the following controls give the appearance of editing multiple different values. |

### Static Methods

| Method | Description |
| --- | --- |
| [BeginChangeCheck](EditorGUI.BeginChangeCheck.md) | Starts a new code block to check for GUI changes. |
| [BeginDisabledGroup](EditorGUI.BeginDisabledGroup.md) | Create a group of controls that can be disabled. |
| [BeginFoldoutHeaderGroup](EditorGUI.BeginFoldoutHeaderGroup.md) | Make a label with a foldout arrow to the left of it. |
| [BeginProperty](EditorGUI.BeginProperty.md) | Create a Property wrapper, useful for making regular GUI controls work with SerializedProperty. |
| [BoundsField](EditorGUI.BoundsField.md) | Makes Center and Extents field for entering a Bounds. |
| [BoundsIntField](EditorGUI.BoundsIntField.md) | Makes Position and Size field for entering a BoundsInt. |
| [ColorField](EditorGUI.ColorField.md) | Makes a field for selecting a Color. |
| [CurveField](EditorGUI.CurveField.md) | Makes a field for editing an AnimationCurve. |
| [DelayedDoubleField](EditorGUI.DelayedDoubleField.md) | Makes a delayed text field for entering doubles. |
| [DelayedFloatField](EditorGUI.DelayedFloatField.md) | Makes a delayed text field for entering floats. |
| [DelayedIntField](EditorGUI.DelayedIntField.md) | Makes a delayed text field for entering integers. |
| [DelayedTextField](EditorGUI.DelayedTextField.md) | Makes a delayed text field. |
| [DoubleField](EditorGUI.DoubleField.md) | Makes a text field for entering doubles. |
| [DrawPreviewTexture](EditorGUI.DrawPreviewTexture.md) | Draws the texture within a rectangle. |
| [DrawRect](EditorGUI.DrawRect.md) | Draws a filled rectangle of color at the specified position and size within the current editor window. |
| [DrawTextureAlpha](EditorGUI.DrawTextureAlpha.md) | Draws the alpha channel of a texture within a rectangle. |
| [DropdownButton](EditorGUI.DropdownButton.md) | Makes a button that reacts to mouse down, for displaying your own dropdown content. |
| [DropShadowLabel](EditorGUI.DropShadowLabel.md) | Draws a label with a drop shadow. |
| [EndChangeCheck](EditorGUI.EndChangeCheck.md) | Ends a code block and checks for any GUI changes. |
| [EndDisabledGroup](EditorGUI.EndDisabledGroup.md) | Ends a disabled group started with BeginDisabledGroup. |
| [EndFoldoutHeaderGroup](EditorGUI.EndFoldoutHeaderGroup.md) | Closes a group started with BeginFoldoutHeaderGroup. Additional resources: EditorGUILayout.BeginFoldoutHeaderGroup. |
| [EndProperty](EditorGUI.EndProperty.md) | Ends a Property wrapper started with BeginProperty. |
| [EnumFlagsField](EditorGUI.EnumFlagsField.md) | Displays a menu with an option for every value of the enum type when clicked. An option for the value 0 with name "Nothing" and an option for the value ~0 (that is, all bits set) with the name "Everything" are always displayed at the top of the menu. The names for the values 0 and ~0 can be overriden by defining these values in the enum type. |
| [EnumPopup](EditorGUI.EnumPopup.md) | Makes an enum popup selection field. |
| [FloatField](EditorGUI.FloatField.md) | Makes a text field for entering floats. |
| [FocusTextInControl](EditorGUI.FocusTextInControl.md) | Move keyboard focus to a named text field and begin editing of the content. |
| [Foldout](EditorGUI.Foldout.md) | Makes a label with a foldout arrow to the left of it. |
| [GetPropertyHeight](EditorGUI.GetPropertyHeight.md) | Get the height needed for a PropertyField control. |
| [GradientField](EditorGUI.GradientField.md) | Makes a field for editing a Gradient. |
| [HandlePrefixLabel](EditorGUI.HandlePrefixLabel.md) | Makes a label for some control. |
| [HelpBox](EditorGUI.HelpBox.md) | Makes a help box with a message to the user. |
| [InspectorTitlebar](EditorGUI.InspectorTitlebar.md) | Makes an inspector-window-like titlebar. |
| [IntField](EditorGUI.IntField.md) | Makes a text field for entering integers. |
| [IntPopup](EditorGUI.IntPopup.md) | Makes an integer popup selection field. |
| [IntSlider](EditorGUI.IntSlider.md) | Makes a slider the user can drag to change an integer value between a min and a max. |
| [LabelField](EditorGUI.LabelField.md) | Makes a label field. (Useful for showing read-only info.) |
| [LargeSplitButtonWithDropdownList](EditorGUI.LargeSplitButtonWithDropdownList.md) | Creates a large button that contains a regular button section and an arrow to open a dropdown menu. |
| [LayerField](EditorGUI.LayerField.md) | Makes a layer selection field. |
| [LinkButton](EditorGUI.LinkButton.md) | Make a clickable link label. |
| [LogarithmicIntSlider](EditorGUI.LogarithmicIntSlider.md) | Makes a text field for entering an integer on a logarithmic scale. |
| [LongField](EditorGUI.LongField.md) | Makes a text field for entering long integers. |
| [MaskField](EditorGUI.MaskField.md) | Makes a field for masks. |
| [MinMaxSlider](EditorGUI.MinMaxSlider.md) | Makes a special slider the user can use to specify a range between a min and a max. |
| [MultiFloatField](EditorGUI.MultiFloatField.md) | Makes a multi-control with text fields for entering multiple floats in the same line. |
| [MultiIntField](EditorGUI.MultiIntField.md) | Makes a multi-control with text fields for entering multiple integers in the same line. |
| [MultiPropertyField](EditorGUI.MultiPropertyField.md) | Makes a multi-control with several property fields in the same line. |
| [ObjectField](EditorGUI.ObjectField.md) | Makes an object field. You can assign objects either by drag and drop objects or by selecting an object using the Object Picker. |
| [PasswordField](EditorGUI.PasswordField.md) | Makes a text field where the user can enter a password. |
| [Popup](EditorGUI.Popup.md) | Makes a generic popup selection field. |
| [PrefixLabel](EditorGUI.PrefixLabel.md) | Makes a label in front of some control. |
| [ProgressBar](EditorGUI.ProgressBar.md) | Makes a progress bar. |
| [PropertyField](EditorGUI.PropertyField.md) | Use this to make a field for a SerializedProperty in the Editor. |
| [RectField](EditorGUI.RectField.md) | Makes an X, Y, W, and H field for entering a Rect. |
| [RectIntField](EditorGUI.RectIntField.md) | Makes an X, Y, W, and H field for entering a RectInt. |
| [RenderingLayerMaskField](EditorGUI.RenderingLayerMaskField.md) | Makes a rendering layer selection field. |
| [SelectableLabel](EditorGUI.SelectableLabel.md) | Makes a selectable label field. (Useful for showing read-only info that can be copy-pasted.) |
| [Slider](EditorGUI.Slider.md) | Makes a slider the user can drag to change a value between a min and a max. |
| [TagField](EditorGUI.TagField.md) | Makes a tag selection field. |
| [TextArea](EditorGUI.TextArea.md) | Makes a text area. |
| [TextField](EditorGUI.TextField.md) | Makes a text field. |
| [Toggle](EditorGUI.Toggle.md) | Makes a toggle. |
| [ToggleLeft](EditorGUI.ToggleLeft.md) | Makes a toggle field where the toggle is to the left and the label immediately to the right of it. |
| [Vector2Field](EditorGUI.Vector2Field.md) | Makes an X and Y field for entering a Vector2. |
| [Vector2IntField](EditorGUI.Vector2IntField.md) | Makes an X and Y integer field for entering a Vector2Int. |
| [Vector3Field](EditorGUI.Vector3Field.md) | Makes an X, Y, and Z field for entering a Vector3. |
| [Vector3IntField](EditorGUI.Vector3IntField.md) | Makes an X, Y, and Z integer field for entering a Vector3Int. |
| [Vector4Field](EditorGUI.Vector4Field.md) | Makes an X, Y, Z, and W field for entering a Vector4. |

### Events

| Event | Description |
| --- | --- |
| [hyperLinkClicked](EditorGUI-hyperLinkClicked.md) | Event used to react on clicks on a text hyperlink part. |
