---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.WindowFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.WindowFunction.html"
source_sha256: 91c4dad686e358791d44b3780f896ff451a1dfe19ec911628269b0e1d77a3e86
---

# [GUI](GUI.md).WindowFunction

## Declaration

```csharp
public delegate void WindowFunction(int id);
```

### Description

Callback to draw GUI within a window (used with [GUI.Window](GUI.Window.md)).

This function takes the ID number of the window to be drawn. Its body should contain GUI calls to display the window, much like a standard OnGUI function. This function can then be passed as a parameter to [GUI.Window](GUI.Window.md) to draw the appropriate contents.
