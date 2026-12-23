---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ScrollViewScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ScrollViewScope-ctor.html"
source_sha256: bf5b9d61f8dde222d2cffd948332b4e9eab83a6226bf4e2e817d106113aa5bce
---

# EditorGUILayout.ScrollViewScope Constructor

## Declaration

```csharp
public EditorGUILayout.ScrollViewScope(Vector2 scrollPosition,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public EditorGUILayout.ScrollViewScope(Vector2 scrollPosition,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public EditorGUILayout.ScrollViewScope(Vector2 scrollPosition,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public EditorGUILayout.ScrollViewScope(Vector2 scrollPosition,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public EditorGUILayout.ScrollViewScope(Vector2 scrollPosition,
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
| scrollPosition | The scroll position to use. |
| alwaysShowHorizontal | Whether to always show the horizontal scrollbar. If false, it is only shown when the content inside the ScrollView is wider than the scrollview itself. |
| alwaysShowVertical | Whether to always show the vertical scrollbar. If false, it is only shown when the content inside the ScrollView is higher than the scrollview itself. |
| horizontalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the horizontal scrollbar. If left out, the `horizontalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |
| verticalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the vertical scrollbar. If left out, the `verticalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |

### Description

Create a new ScrollViewScope and begin the corresponding ScrollView.
