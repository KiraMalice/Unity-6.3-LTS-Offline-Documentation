---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.ModalWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.ModalWindow.html"
source_sha256: d684b77feb6b72169a2cedebf60aca670cebf68134bd1db426437a5991cf9d6c
---

# [GUI](GUI.md).ModalWindow

## Declaration

```csharp
public static Rect ModalWindow(int id,
Rect clientRect,
GUI.WindowFunction func,
string text);
```

## Declaration

```csharp
public static Rect ModalWindow(int id,
Rect clientRect,
GUI.WindowFunction func,
Texture image);
```

## Declaration

```csharp
public static Rect ModalWindow(int id,
Rect clientRect,
GUI.WindowFunction func,
GUIContent content);
```

## Declaration

```csharp
public static Rect ModalWindow(int id,
Rect clientRect,
GUI.WindowFunction func,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static Rect ModalWindow(int id,
Rect clientRect,
GUI.WindowFunction func,
Texture image,
GUIStyle style);
```

## Declaration

```csharp
public static Rect ModalWindow(int id,
Rect clientRect,
GUI.WindowFunction func,
GUIContent content,
GUIStyle style);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| id | A unique id number. |
| clientRect | Position and size of the window. |
| func | A function which contains the immediate mode GUI code to draw the contents of your window. |
| text | Text to appear in the title-bar area of the window, if any. |
| image | An image to appear in the title bar of the window, if any. |
| content | GUIContent to appear in the title bar of the window, if any. |
| style | Style to apply to the window. |

### Description

Show a Modal Window.

Similar to [GUI.Window](GUI.Window.md), however the window will always be on top of all other GUI, and while displayed, is guaranteed to be sole recipient of all GUI input and events. While a ModalWindow is being displayed, other controls will not be processing input. Note that only one ModalWindow can be displayed at a time.
