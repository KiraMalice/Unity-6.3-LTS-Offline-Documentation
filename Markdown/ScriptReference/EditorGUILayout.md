---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.html"
source_sha256: 48d5a31462883035c6bcda28de8a5c1863ee9a6517c351768af348e7d69fec04
---

# EditorGUILayout

class in
UnityEditor

## Declaration

```csharp

```

### Description

Auto laid out version of [EditorGUI](EditorGUI.md).

This class contains much of the same functionality as [EditorGUI](EditorGUI.md), with the added benefit that the layout is done automatically. This is useful for arranging buttons and other GUI elements when you are not worried about the exact pixel positions of each element and are only interested in the relative placement of your elements.  
  
 EditorGUILayout has two main kinds of methods: Methods to define an area, and methods to create GUI elements. If an element is defined outside an area, by default it will be vertically aligned.  
  
 Methods for defining areas will often be split into a method starting with the word "Begin" and a starting with the word "End". For example, [EditorGUILayout.BeginHorizontal](EditorGUILayout.BeginHorizontal.md) and [EditorGUILayout.EndHorizontal](EditorGUILayout.EndHorizontal.md). Any [EditorGUI](EditorGUI.md) or [EditorGUILayout](EditorGUILayout.md) code that goes in between a "Begin" method and an "End" method will be placed next to each other in your GUI according to which area method you used. For example, all elements placed after a [EditorGUILayout.BeginHorizontal](EditorGUILayout.BeginHorizontal.md) call will be aligned horizontally next to one another in your GUI. It is possible to have an area within an area, but note that you have to have a corresponding End call for every Begin call or else you will run into errors.  
  
 One way in which EditorGUILayout differs from [GUILayout](GUILayout.md) is while [GUILayout.BeginHorizontal](GUILayout.BeginHorizontal.md) and other similar methods have no return type, EditorGUILayout returns the [Rect](Rect.md) created by the area. This Rect can then be passed to non EditorGUILayout methods to include them within the area demarcated by EditorGUILayout methods.  
  
 Based on which of the "Begin" methods you use, the return type and the exact method of using it will vary somewhat. Whenever possible, check the documentation for each method you use to ensure you use it correctly.  
  
 Once you've defined an area within your code, you can populate your GUI with fields that will comprise the elements that can be seen or interacted with by your users. Some examples of methods used to create fields are [EditorGUILayout.LabelField](EditorGUILayout.LabelField.md), [EditorGUILayout.PasswordField](EditorGUILayout.PasswordField.md), and [EditorGUILayout.Toggle](EditorGUILayout.Toggle.md).  
  
 EditorGUILayout methods are used along with [GUILayout](GUILayout.md) and [EditorGUI](EditorGUI.md) methods to create a fully functioning GUI. Some methods are only present in one of these APIs, so it's good to check between all of them if you can't find a specific element you'd like to use. For example, to create a button, you'll want to use [GUILayout.Button](GUILayout.Button.md).

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class EditorGUILayoutExample : EditorWindow
{
    Vector2 scrollPos;
    string t = "This is a label inside a Scroll view!";

    [MenuItem("Examples/EditorGUILayout Example")]
    static void Init()
    {
        EditorGUILayoutExample window = (EditorGUILayoutExample)EditorWindow.GetWindow(typeof(EditorGUILayoutExample), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        // Creates a horizontally laid out group
        EditorGUILayout.BeginHorizontal();

        // Creates a ScrollView within that group
        scrollPos =
            EditorGUILayout.BeginScrollView(scrollPos, GUILayout.Width(100), GUILayout.Height(100));

        // Creates a label element within the ScrollView
        GUILayout.Label(t);

        // Ends the ScrollView
        EditorGUILayout.EndScrollView();

        // Places a button within the Horizontal area, but outside the ScrollView
        if (GUILayout.Button("Add More Text", GUILayout.Width(100), GUILayout.Height(100)))
            t += " \nAnd this is more text!";

        // Ends the Horizontal area
        EditorGUILayout.EndHorizontal();

        // Places a button outside the Horizontal area
        if (GUILayout.Button("Clear"))
            t = "";
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [BeginBuildTargetSelectionGrouping](EditorGUILayout.BeginBuildTargetSelectionGrouping.md) | Begin a build target grouping and get the selected BuildTargetGroup back. |
| [BeginFadeGroup](EditorGUILayout.BeginFadeGroup.md) | Begins a group that can be be hidden/shown and the transition will be animated. |
| [BeginFoldoutHeaderGroup](EditorGUILayout.BeginFoldoutHeaderGroup.md) | Make a label with a foldout arrow to the left of it. |
| [BeginHorizontal](EditorGUILayout.BeginHorizontal.md) | Begin a horizontal group and get its rect back. |
| [BeginScrollView](EditorGUILayout.BeginScrollView.md) | Begin an automatically laid out scrollview. |
| [BeginToggleGroup](EditorGUILayout.BeginToggleGroup.md) | Begin a vertical group with a toggle to enable or disable all the controls within at once. |
| [BeginVertical](EditorGUILayout.BeginVertical.md) | Begin a vertical group and get its rect back. |
| [BoundsField](EditorGUILayout.BoundsField.md) | Make Center & Extents field for entering a Bounds. |
| [BoundsIntField](EditorGUILayout.BoundsIntField.md) | Make Position & Size field for entering a BoundsInt. |
| [ColorField](EditorGUILayout.ColorField.md) | Make a field for selecting a Color. |
| [CurveField](EditorGUILayout.CurveField.md) | Make a field for editing an AnimationCurve. |
| [DelayedDoubleField](EditorGUILayout.DelayedDoubleField.md) | Make a delayed text field for entering doubles. |
| [DelayedFloatField](EditorGUILayout.DelayedFloatField.md) | Make a delayed text field for entering floats. |
| [DelayedIntField](EditorGUILayout.DelayedIntField.md) | Make a delayed text field for entering integers. |
| [DelayedTextField](EditorGUILayout.DelayedTextField.md) | Make a delayed text field. |
| [DoubleField](EditorGUILayout.DoubleField.md) | Make a text field for entering double values. |
| [DropdownButton](EditorGUILayout.DropdownButton.md) | Make a button that reacts to mouse down, for displaying your own dropdown content. |
| [EditorToolbar](EditorGUILayout.EditorToolbar.md) | Makes a toolbar populated with the specified collection of editor tools. |
| [EditorToolbarForTarget](EditorGUILayout.EditorToolbarForTarget.md) | Makes a toolbar populated with the collection of editor tools that match the EditorToolAttribute of the target object. |
| [EndBuildTargetSelectionGrouping](EditorGUILayout.EndBuildTargetSelectionGrouping.md) | Close a group started with BeginBuildTargetSelectionGrouping. |
| [EndFadeGroup](EditorGUILayout.EndFadeGroup.md) | Closes a group started with BeginFadeGroup. |
| [EndFoldoutHeaderGroup](EditorGUILayout.EndFoldoutHeaderGroup.md) | Closes a group started with BeginFoldoutHeaderGroup. |
| [EndHorizontal](EditorGUILayout.EndHorizontal.md) | Close a group started with BeginHorizontal. |
| [EndScrollView](EditorGUILayout.EndScrollView.md) | Ends a scrollview started with a call to BeginScrollView. |
| [EndToggleGroup](EditorGUILayout.EndToggleGroup.md) | Close a group started with BeginToggleGroup. |
| [EndVertical](EditorGUILayout.EndVertical.md) | Close a group started with BeginVertical. |
| [EnumFlagsField](EditorGUILayout.EnumFlagsField.md) | Displays a menu with an option for every value of the enum type when clicked. |
| [EnumPopup](EditorGUILayout.EnumPopup.md) | Make an enum popup selection field. |
| [FloatField](EditorGUILayout.FloatField.md) | Make a text field for entering float values. |
| [Foldout](EditorGUILayout.Foldout.md) | Make a label with a foldout arrow to the left of it. |
| [GetControlRect](EditorGUILayout.GetControlRect.md) | Get a rect for an Editor control. |
| [GradientField](EditorGUILayout.GradientField.md) | Make a field for editing a Gradient. |
| [HelpBox](EditorGUILayout.HelpBox.md) | Make a help box with a message to the user. |
| [InspectorTitlebar](EditorGUILayout.InspectorTitlebar.md) | Make an inspector-window-like titlebar. |
| [IntField](EditorGUILayout.IntField.md) | Make a text field for entering integers. |
| [IntPopup](EditorGUILayout.IntPopup.md) | Make an integer popup selection field. |
| [IntSlider](EditorGUILayout.IntSlider.md) | Make a slider the user can drag to change an integer value between a min and a max. |
| [LabelField](EditorGUILayout.LabelField.md) | Make a label field. (Useful for showing read-only info.) |
| [LayerField](EditorGUILayout.LayerField.md) | Make a layer selection field. |
| [LinkButton](EditorGUILayout.LinkButton.md) | Make a clickable link label. |
| [LongField](EditorGUILayout.LongField.md) | Make a text field for entering long integers. |
| [MaskField](EditorGUILayout.MaskField.md) | Make a field for masks. |
| [MinMaxSlider](EditorGUILayout.MinMaxSlider.md) | Make a special slider the user can use to specify a range between a min and a max. |
| [ObjectField](EditorGUILayout.ObjectField.md) | Make a field to receive any object type. |
| [PasswordField](EditorGUILayout.PasswordField.md) | Make a text field where the user can enter a password. |
| [Popup](EditorGUILayout.Popup.md) | Make a generic popup selection field. |
| [PrefixLabel](EditorGUILayout.PrefixLabel.md) | Make a label in front of some control. |
| [PropertyField](EditorGUILayout.PropertyField.md) | Make a field for SerializedProperty. |
| [RectField](EditorGUILayout.RectField.md) | Make an X, Y, W & H field for entering a Rect. |
| [RectIntField](EditorGUILayout.RectIntField.md) | Make an X, Y, W & H field for entering a RectInt. |
| [RenderingLayerMaskField](EditorGUILayout.RenderingLayerMaskField.md) | Makes a layer selection field. |
| [SelectableLabel](EditorGUILayout.SelectableLabel.md) | Make a selectable label field. (Useful for showing read-only info that can be copy-pasted.) |
| [Slider](EditorGUILayout.Slider.md) | Make a slider the user can drag to change a value between a min and a max. |
| [Space](EditorGUILayout.Space.md) | Make a small space between the previous control and the following. |
| [TagField](EditorGUILayout.TagField.md) | Make a tag selection field. |
| [TextArea](EditorGUILayout.TextArea.md) | Make a text area. |
| [TextField](EditorGUILayout.TextField.md) | Make a text field. |
| [Toggle](EditorGUILayout.Toggle.md) | Make a toggle. |
| [ToggleLeft](EditorGUILayout.ToggleLeft.md) | Make a toggle field where the toggle is to the left and the label immediately to the right of it. |
| [ToolContextToolbar](EditorGUILayout.ToolContextToolbar.md) | Makes a toolbar populated with the specified collection of editor tool contexts. |
| [ToolContextToolbarForTarget](EditorGUILayout.ToolContextToolbarForTarget.md) | Makes a toolbar populated with the collection of EditorToolContext that match the EditorToolContextAttribute.targetType of the target object. |
| [Vector2Field](EditorGUILayout.Vector2Field.md) | Make an X & Y field for entering a Vector2. |
| [Vector2IntField](EditorGUILayout.Vector2IntField.md) | Make an X & Y integer field for entering a Vector2Int. |
| [Vector3Field](EditorGUILayout.Vector3Field.md) | Make an X, Y & Z field for entering a Vector3. |
| [Vector3IntField](EditorGUILayout.Vector3IntField.md) | Make an X, Y & Z integer field for entering a Vector3Int. |
| [Vector4Field](EditorGUILayout.Vector4Field.md) | Make an X, Y, Z & W field for entering a Vector4. |
