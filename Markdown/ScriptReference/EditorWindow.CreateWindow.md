---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.CreateWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.CreateWindow.html"
source_sha256: fb2e870073cb3acd61024fec69e126c9631f54b72e34ed77717fda737f14f883
---

# [EditorWindow](EditorWindow.md).CreateWindow

## Declaration

```csharp
public static T CreateWindow(params Type[] desiredDockNextTo);
```

## Declaration

```csharp
public static T CreateWindow(string title,
params Type[] desiredDockNextTo);
```

### Parameters

| Parameter | Description |
| --- | --- |
| T | The type of the window. Must derive from EditorWindow. |
| title | The title of the created window. If this value is null, use the class name as title. |
| desiredDockNextTo | An array of EditorWindow types that the window will attempt to dock onto. |

### Description

Creates an EditorWindow of type `T`.

Creates and shows a new window and returns the instance of it.
