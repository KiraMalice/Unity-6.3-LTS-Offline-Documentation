---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.SearchField-autoSetFocusOnFindCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.SearchField-autoSetFocusOnFindCommand.html"
source_sha256: a6fedbb4b8603b35071ff3164790f0e72ff8c163f674b4f630d5828956f473b0
---

# [SearchField](IMGUI.Controls.SearchField.md).autoSetFocusOnFindCommand

## Declaration

```csharp
public bool autoSetFocusOnFindCommand;
```

### Description

Changes the keyboard focus to the search field when the user presses ‘Ctrl/Cmd + F’ when set to true. It is true by default.

An ExecuteCommand event is dispatched when a user presses ‘Ctrl/Cmd + F’. The search field automatically handles this event and sets the keyboard focus on the text field.
This behavior can be disabled by setting autoSetFocusOnFindCommand to false. It is true by default.
