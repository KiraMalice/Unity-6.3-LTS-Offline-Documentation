---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.GetWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.GetWindow.html"
source_sha256: 34d14d33d7ac55e6042b2dc4cad1037478b2f56e93f8174b15cae7f91af5f493
---

# [EditorWindow](EditorWindow.md).GetWindow

## Declaration

```csharp
public static EditorWindow GetWindow(Type windowType,
bool utility = false,
string title = null,
bool focus = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| windowType | The type of the window. Must derive from EditorWindow. |
| utility | Set this to true, to create a floating utility window, false to create a normal window. |
| title | If GetWindow creates a new window, it will get this title. If this value is null, use the class name as title. |
| focus | Whether to give the window focus, if it already exists. (If GetWindow creates a new window, it will always get focus). |

### Returns

**EditorWindow**
An EditorWindow instance of `windowType`.

### Description

Returns the first EditorWindow of type `windowType` which is currently on the screen.

If there is none, creates and shows new window and returns the instance of it.  
  
![](../../StaticFiles/ScriptRefImages/GetWindowEx.png)  
*Simple Empty non-dockable window.*

```csharp
using UnityEngine;
using UnityEditor;

// Simple script that creates a new non-dockable window.
public class EditorWindowTest : EditorWindow
{
    [MenuItem("Examples/Display simple Window")]
    static void Initialize()
    {
        var window = (EditorWindowTest)EditorWindow.GetWindow(typeof(EditorWindowTest), true, "My Empty Window");
    }
}
```

---

## Declaration

```csharp
public static T GetWindow();
```

## Declaration

```csharp
public static T GetWindow(bool utility);
```

## Declaration

```csharp
public static T GetWindow(bool utility,
string title);
```

## Declaration

```csharp
public static T GetWindow(string title);
```

## Declaration

```csharp
public static T GetWindow(string title,
bool focus);
```

## Declaration

```csharp
public static T GetWindow(bool utility,
string title,
bool focus);
```

### Parameters

| Parameter | Description |
| --- | --- |
| T | The type of the window. Must derive from EditorWindow. |
| utility | Set this to true, to create a floating utility window, false to create a normal window. |
| title | If GetWindow creates a new window, it will get this title. If this value is null, use the class name as title. |
| focus | Whether to give the window focus, if it already exists. (If GetWindow creates a new window, it will always get focus). |

### Returns

**T**
An EditorWindow instance of type `T`.

### Description

Returns the first EditorWindow of type `T` which is currently on the screen.

If there is none, creates and shows new window and returns the instance of it.

---

## Declaration

```csharp
public static T GetWindow(params Type[] desiredDockNextTo);
```

## Declaration

```csharp
public static T GetWindow(string title,
params Type[] desiredDockNextTo);
```

## Declaration

```csharp
public static T GetWindow(string title,
bool focus,
params Type[] desiredDockNextTo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| T | The type of the window. Must derive from EditorWindow. |
| title | If GetWindow creates a new window, it will get this title. If this value is null, use the class name as title. |
| desiredDockNextTo | An array of EditorWindow types that the window will attempt to dock onto. |
| focus | Whether to give the window focus, if it already exists. (If GetWindow creates a new window, it will always get focus). |

### Returns

**T**
An EditorWindow instance of type `T`.

### Description

Returns the first EditorWindow of type `T` which is currently on the screen.

If there is none, creates and shows new window and returns the instance of it.
The created window will attempt to be docked next to the first founds specified window type.
