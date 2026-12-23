---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle.GetCursorStringIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle.GetCursorStringIndex.html"
source_sha256: a37d2f02ae9f085eef787c03cf9a8037686f721c40cb091717a617f61cff972f
---

# [GUIStyle](GUIStyle.md).GetCursorStringIndex

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public int GetCursorStringIndex(Rect position,
GUIContent content,
Vector2 cursorPixelPosition);
```

### Description

Get the cursor position (indexing into contents.text) when the user clicked at cursorPixelPosition.

This does not respect any images inside content.
