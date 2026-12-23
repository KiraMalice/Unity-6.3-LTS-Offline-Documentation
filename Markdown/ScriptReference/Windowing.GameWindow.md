---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.html"
source_sha256: 2b9d13132473ff1a1eb0114e57b0893dbfa66e2f55e4acafff720556dabba035
---

# GameWindow

class in
UnityEngine.Windowing

## Declaration

```csharp

```

### Description

Represents a native OS window managed by Unity's windowing system. This API is currently available only in EmbeddedLinux and QNX platforms.

The GameWindow class provides APIs to query and control window properties such as title, size, position, display, and fullscreen mode. It also supports asynchronous operations for moving, resizing, and destroying windows.

### Static Properties

| Property | Description |
| --- | --- |
| [Main](Windowing.GameWindow.Main.md) | Gets the main window of the application. |

### Public Methods

| Method | Description |
| --- | --- |
| [DisposeAsync](Windowing.GameWindow.DisposeAsync.md) | Asynchronously disposes of the window and releases its resources. |
| [GetDisplayInfo](Windowing.GameWindow.GetDisplayInfo.md) | Gets the display information of the display that holds the window. |
| [GetFullScreenMode](Windowing.GameWindow.GetFullScreenMode.md) | Gets the full-screen mode of the window. |
| [GetHashCode](Windowing.GameWindow.GetHashCode.md) | Returns the hash code for this window. |
| [GetHeight](Windowing.GameWindow.GetHeight.md) | Gets the height of the window. |
| [GetLogicalDpi](Windowing.GameWindow.GetLogicalDpi.md) | Gets the logical DPI of the window. |
| [GetPosition](Windowing.GameWindow.GetPosition.md) | Gets the position of the window relative to the top-left corner of the screen. |
| [GetResolution](Windowing.GameWindow.GetResolution.md) | Gets the resolution of the window. |
| [GetTitle](Windowing.GameWindow.GetTitle.md) | Gets the title of the window. |
| [GetWidth](Windowing.GameWindow.GetWidth.md) | Gets the width of the window. |
| [IsMain](Windowing.GameWindow.IsMain.md) | Returns true if this window is the main application window. |
| [IsValid](Windowing.GameWindow.IsValid.md) | Returns true if this window is valid and not destroyed. |
| [MoveTo](Windowing.GameWindow.MoveTo.md) | Moves the window to a new position on its current display asynchronously. |
| [SetResolution](Windowing.GameWindow.SetResolution.md) | Sets the resolution of the window. |
| [SetTitle](Windowing.GameWindow.SetTitle.md) | Sets the title of the window. |
