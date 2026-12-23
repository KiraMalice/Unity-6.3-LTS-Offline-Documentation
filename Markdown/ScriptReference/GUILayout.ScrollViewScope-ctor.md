---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.ScrollViewScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.ScrollViewScope-ctor.html"
source_sha256: 6a8d8ace0f33b5275e971db1d7b3ede752abbdeb3037d0241c08ac8b051a427b
---

# GUILayout.ScrollViewScope Constructor

## Declaration

```csharp
public GUILayout.ScrollViewScope(Vector2 scrollPosition,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.ScrollViewScope(Vector2 scrollPosition,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.ScrollViewScope(Vector2 scrollPosition,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.ScrollViewScope(Vector2 scrollPosition,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.ScrollViewScope(Vector2 scrollPosition,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.ScrollViewScope(Vector2 scrollPosition,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar,
GUIStyle background,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scrollPosition | The position to use display. |
| alwaysShowHorizontal | Optional parameter to always show the horizontal scrollbar. If false or left out, it is only shown when the content inside the ScrollView is wider than the scrollview itself. |
| alwaysShowVertical | Optional parameter to always show the vertical scrollbar. If false or left out, it is only shown when content inside the ScrollView is taller than the scrollview itself. |
| horizontalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the horizontal scrollbar. If left out, the `horizontalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |
| verticalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the vertical scrollbar. If left out, the `verticalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |

### Description

Create a new ScrollViewScope and begin the corresponding ScrollView.
