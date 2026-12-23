---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.SearchField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.SearchField.html"
source_sha256: d979f8d6a243d726d75ddabd2d843d5efa9d5574088277577bf4923d7a74e653
---

# SearchField

class in
UnityEditor.IMGUI.Controls

## Declaration

```csharp

```

### Description

The SearchField control creates a text field for a user to input text that can be used for searching.

It comes in two UI styles: one for normal usage and one for toolbars.

### Properties

| Property | Description |
| --- | --- |
| [autoSetFocusOnFindCommand](IMGUI.Controls.SearchField-autoSetFocusOnFindCommand.md) | Changes the keyboard focus to the search field when the user presses ‘Ctrl/Cmd + F’ when set to true. It is true by default. |
| [searchFieldControlID](IMGUI.Controls.SearchField-searchFieldControlID.md) | This is the controlID used for the text field to obtain keyboard focus. |

### Public Methods

| Method | Description |
| --- | --- |
| [HasFocus](IMGUI.Controls.SearchField.HasFocus.md) | This function returns true if the search field has keyboard focus. |
| [OnGUI](IMGUI.Controls.SearchField.OnGUI.md) | This function displays the search field with the default UI style and uses the GUILayout class to automatically calculate the position and size of the Rect it is rendered to. Pass an optional list to specify extra layout properties. |
| [OnToolbarGUI](IMGUI.Controls.SearchField.OnToolbarGUI.md) | This function displays the search field with the toolbar UI style and uses the GUILayout class to automatically calculate the position and size of the Rect it is rendered to. Pass an optional list to specify extra layout properties. |
| [SetFocus](IMGUI.Controls.SearchField.SetFocus.md) | This function changes keyboard focus to the search field so a user can start typing. |

### Events

| Event | Description |
| --- | --- |
| [downOrUpArrowKeyPressed](IMGUI.Controls.SearchField-downOrUpArrowKeyPressed.md) | This event is dispatched when the focused search field detects that the down or up key is pressed and can be used to change keyboard focus to another control, such as the TreeView. |

### Delegates

| Delegate | Description |
| --- | --- |
| [SearchFieldCallback](IMGUI.Controls.SearchField.SearchFieldCallback.md) | This is a generic callback delegate for SearchField events and does not take any parameters. |
