---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.html"
source_sha256: 165d0259fed497ef8cb936669d3026e28d1d51b0d191f932c3e9f1986724c28e
---

# GUILayout

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

The GUILayout class is the interface for Unity gui with automatic layout. Unlike the standard GUI class which requires manual coordinates, GUILayout arranges controls based on their content and container.

```csharp
// This example creates a simple UI using the IMGUI system.
using UnityEngine;

public class Example : MonoBehaviour
{
    private string playerName = "";
    private int playerAge = 0;

    void OnGUI()
    {
        // Begin a horizontal group
        GUILayout.BeginHorizontal();

        // Add GUI elements that will be arranged horizontally
        GUILayout.Label("Name: ", GUILayout.Width(50));
        playerName = GUILayout.TextField(playerName, GUILayout.Width(100));

        GUILayout.Label("Age: ", GUILayout.Width(40));
        playerAge = int.Parse(GUILayout.TextField(playerAge.ToString(), GUILayout.Width(30)));

        // End the horizontal group
        GUILayout.EndHorizontal();
    }
}
```

Additional resources: [GUI Layout tutorial](../Manual/gui-Layout.md).

### Static Methods

| Method | Description |
| --- | --- |
| [BeginArea](GUILayout.BeginArea.md) | Begin a GUILayout block of GUI controls in a fixed screen area. |
| [BeginHorizontal](GUILayout.BeginHorizontal.md) | Begin a Horizontal control group. |
| [BeginScrollView](GUILayout.BeginScrollView.md) | Begin an automatically laid out scrollview. |
| [BeginVertical](GUILayout.BeginVertical.md) | Begin a vertical control group. |
| [Box](GUILayout.Box.md) | Make an auto-layout box. |
| [Button](GUILayout.Button.md) | Make a single press button. |
| [EndArea](GUILayout.EndArea.md) | Close a GUILayout block started with BeginArea. |
| [EndHorizontal](GUILayout.EndHorizontal.md) | Close a group started with BeginHorizontal. |
| [EndScrollView](GUILayout.EndScrollView.md) | End a scroll view begun with a call to BeginScrollView. |
| [EndVertical](GUILayout.EndVertical.md) | Close a group started with BeginVertical. |
| [ExpandHeight](GUILayout.ExpandHeight.md) | Option passed to a control to allow or disallow vertical expansion. |
| [ExpandWidth](GUILayout.ExpandWidth.md) | Option passed to a control to allow or disallow horizontal expansion. |
| [FlexibleSpace](GUILayout.FlexibleSpace.md) | Insert a flexible space element. |
| [Height](GUILayout.Height.md) | Option passed to a control to give it an absolute height. |
| [HorizontalScrollbar](GUILayout.HorizontalScrollbar.md) | Make a horizontal scrollbar. |
| [HorizontalSlider](GUILayout.HorizontalSlider.md) | A horizontal slider the user can drag to change a value between a min and a max. |
| [Label](GUILayout.Label.md) | Make an auto-layout label. |
| [MaxHeight](GUILayout.MaxHeight.md) | Option passed to a control to specify a maximum height. |
| [MaxWidth](GUILayout.MaxWidth.md) | Option passed to a control to specify a maximum width. |
| [MinHeight](GUILayout.MinHeight.md) | Option passed to a control to specify a minimum height. |
| [MinWidth](GUILayout.MinWidth.md) | Option passed to a control to specify a minimum width. |
| [PasswordField](GUILayout.PasswordField.md) | Make a text field where the user can enter a password. |
| [RepeatButton](GUILayout.RepeatButton.md) | Make a repeating button. The button returns true as long as the user holds down the mouse. |
| [SelectionGrid](GUILayout.SelectionGrid.md) | Make a Selection Grid. |
| [Space](GUILayout.Space.md) | Insert a space in the current layout group. |
| [TextArea](GUILayout.TextArea.md) | Make a multi-line text field where the user can edit a string. |
| [TextField](GUILayout.TextField.md) | Make a single-line text field where the user can edit a string. |
| [Toggle](GUILayout.Toggle.md) | Make an on/off toggle button. |
| [Toolbar](GUILayout.Toolbar.md) | Make a toolbar. |
| [VerticalScrollbar](GUILayout.VerticalScrollbar.md) | Make a vertical scrollbar. |
| [VerticalSlider](GUILayout.VerticalSlider.md) | A vertical slider the user can drag to change a value between a min and a max. |
| [Width](GUILayout.Width.md) | Option passed to a control to give it an absolute width. |
| [Window](GUILayout.Window.md) | Make a popup window that layouts its contents automatically. |
