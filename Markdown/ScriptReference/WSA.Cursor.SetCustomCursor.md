---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Cursor.SetCustomCursor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Cursor.SetCustomCursor.html"
source_sha256: be545db907aa0c087d2670c4a36780a5bef7f3b782263bf13248e71b279917d6
---

# [Cursor](WSA.Cursor.md).SetCustomCursor

## Declaration

```csharp
public static void SetCustomCursor(uint id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The cursor resource id. |

### Description

Set a custom cursor.

This creates new CoreCursor(CoreCursorType::Custom, id) and assigns it to CoreIndependentInputSource.PointerCursor if independent input source is enabled, otherwise it's assigned to CoreWindow.PointerCursor.
The resource id for cursor is created inside Win32 .RC file.
**Note:** Passing 0 will reset cursor to the arrow icon.
