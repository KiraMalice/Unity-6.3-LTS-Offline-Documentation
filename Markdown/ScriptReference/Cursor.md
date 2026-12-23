---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cursor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cursor.html"
source_sha256: 001057f6d47e841284e8c820e3c876be9de8ef4f2bddb4b927c4ca50b568bf22
---

# Cursor

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Cursor API for setting the cursor (mouse pointer).

Supports hardware cursors on macOS, Windows and Linux. Falls back to software cursors on unsupported platforms.  
  
**Windows Store Apps**: Supports only one hardware cursor, set via [PlayerSettings.defaultCursor](PlayerSettings-defaultCursor.md), cursors created at runtime using [Cursor.SetCursor](Cursor.SetCursor.md) are treated as software cursors.  
  
**Android**: Supports custom hardware cursors on version 7.0 and later. There is no hardware or software custom cursor support before 7.0.  
  
Textures used as cursors should be marked as such in their import settings.

### Static Properties

| Property | Description |
| --- | --- |
| [lockState](Cursor-lockState.md) | Determines whether the hardware pointer is locked to the center of the view, constrained to the window, or not constrained at all. |
| [visible](Cursor-visible.md) | Determines whether the hardware pointer is visible or not. |

### Static Methods

| Method | Description |
| --- | --- |
| [SetCursor](Cursor.SetCursor.md) | Sets a custom cursor to use as your cursor. |
