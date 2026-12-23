---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.ScrollViewScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.ScrollViewScope-ctor.html"
source_sha256: 244c8010825cdaa6912b0f5d8397818f5b5fe04e634dfb649bd3051be2052041
---

# GUI.ScrollViewScope Constructor

## Declaration

```csharp
public GUI.ScrollViewScope(Rect position,
Vector2 scrollPosition,
Rect viewRect);
```

## Declaration

```csharp
public GUI.ScrollViewScope(Rect position,
Vector2 scrollPosition,
Rect viewRect,
bool alwaysShowHorizontal,
bool alwaysShowVertical);
```

## Declaration

```csharp
public GUI.ScrollViewScope(Rect position,
Vector2 scrollPosition,
Rect viewRect,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar);
```

## Declaration

```csharp
public GUI.ScrollViewScope(Rect position,
Vector2 scrollPosition,
Rect viewRect,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the ScrollView. |
| scrollPosition | The pixel distance that the view is scrolled in the X and Y directions. |
| viewRect | The rectangle used inside the scrollview. |
| alwaysShowHorizontal | Optional parameter to always show the horizontal scrollbar. If false or left out, it is only shown when `clientRect` is wider than `position`. |
| alwaysShowVertical | Optional parameter to always show the vertical scrollbar. If false or left out, it is only shown when `clientRect` is taller than `position`. |
| horizontalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the horizontal scrollbar. If left out, the `horizontalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |
| verticalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the vertical scrollbar. If left out, the `verticalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |

### Description

Create a new ScrollViewScope and begin the corresponding ScrollView.
