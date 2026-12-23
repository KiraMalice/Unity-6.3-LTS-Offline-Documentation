---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.html"
source_sha256: 6104e003862a8b3326ac3c1dc3d6e094fd9da0255f448973248fae8444914ab5
---

# GUI

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

The GUI class is the interface for Unity's GUI with manual positioning.

Additional resources: [GUI tutorial](../Manual/GUIScriptingGuide.md).

### Static Properties

| Property | Description |
| --- | --- |
| [backgroundColor](GUI-backgroundColor.md) | Global tinting color for all background elements rendered by the GUI. |
| [changed](GUI-changed.md) | Returns true if any controls changed the value of the input data. |
| [color](GUI-color.md) | Applies a global tint to the GUI. The tint affects backgrounds and text colors. |
| [contentColor](GUI-contentColor.md) | Tinting color for all text rendered by the GUI. |
| [depth](GUI-depth.md) | The sorting depth of the currently executing GUI behaviour. |
| [enabled](GUI-enabled.md) | Is the GUI enabled? |
| [matrix](GUI-matrix.md) | The GUI transform matrix. |
| [skin](GUI-skin.md) | The global skin to use. |
| [tooltip](GUI-tooltip.md) | The tooltip of the control the mouse is currently over, or which has keyboard focus. (Read Only). |

### Static Methods

| Method | Description |
| --- | --- |
| [BeginGroup](GUI.BeginGroup.md) | Begin a group. Must be matched with a call to EndGroup. |
| [BeginScrollView](GUI.BeginScrollView.md) | Begin a scrolling view inside your GUI. |
| [Box](GUI.Box.md) | Create a Box on the GUI Layer. |
| [BringWindowToBack](GUI.BringWindowToBack.md) | Bring a specific window to back of the floating windows. |
| [BringWindowToFront](GUI.BringWindowToFront.md) | Bring a specific window to front of the floating windows. |
| [Button](GUI.Button.md) | Make a single press button. The user clicks them and something happens immediately. |
| [DragWindow](GUI.DragWindow.md) | Make a window draggable. |
| [DrawTexture](GUI.DrawTexture.md) | Draw a texture within a rectangle. |
| [DrawTextureWithTexCoords](GUI.DrawTextureWithTexCoords.md) | Draw a texture within a rectangle with the given texture coordinates. |
| [EndGroup](GUI.EndGroup.md) | End a group. |
| [EndScrollView](GUI.EndScrollView.md) | Ends a scrollview started with a call to BeginScrollView. |
| [FocusControl](GUI.FocusControl.md) | Move keyboard focus to a named control. |
| [FocusWindow](GUI.FocusWindow.md) | Make a window become the active window. |
| [GetNameOfFocusedControl](GUI.GetNameOfFocusedControl.md) | Get the name of named control that has focus. |
| [HorizontalScrollbar](GUI.HorizontalScrollbar.md) | Make a horizontal scrollbar. Scrollbars are what you use to scroll through a document. Most likely, you want to use scrollViews instead. |
| [HorizontalSlider](GUI.HorizontalSlider.md) | A horizontal slider the user can drag to change a value between a min and a max. |
| [Label](GUI.Label.md) | Make a text or texture label on screen. |
| [ModalWindow](GUI.ModalWindow.md) | Show a Modal Window. |
| [PasswordField](GUI.PasswordField.md) | Make a text field where the user can enter a password. |
| [RepeatButton](GUI.RepeatButton.md) | Make a button that is active as long as the user holds it down. |
| [ScrollTo](GUI.ScrollTo.md) | Scrolls all enclosing scrollviews so they try to make position visible. |
| [SelectionGrid](GUI.SelectionGrid.md) | Make a grid of buttons. |
| [SetNextControlName](GUI.SetNextControlName.md) | Set the name of the next control. |
| [TextArea](GUI.TextArea.md) | Make a Multi-line text area where the user can edit a string. |
| [TextField](GUI.TextField.md) | Make a single-line text field where the user can edit a string. |
| [Toggle](GUI.Toggle.md) | Make an on/off toggle button. |
| [Toolbar](GUI.Toolbar.md) | Make a toolbar. |
| [UnfocusWindow](GUI.UnfocusWindow.md) | Remove focus from all windows. |
| [VerticalScrollbar](GUI.VerticalScrollbar.md) | Make a vertical scrollbar. Scrollbars are what you use to scroll through a document. Most likely, you want to use scrollViews instead. |
| [VerticalSlider](GUI.VerticalSlider.md) | A vertical slider the user can drag to change a value between a min and a max. |
| [Window](GUI.Window.md) | Make a popup window. |

### Delegates

| Delegate | Description |
| --- | --- |
| [WindowFunction](GUI.WindowFunction.md) | Callback to draw GUI within a window (used with GUI.Window). |
