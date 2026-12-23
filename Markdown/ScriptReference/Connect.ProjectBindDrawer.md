---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Connect.ProjectBindDrawer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Connect.ProjectBindDrawer.html"
source_sha256: b5e5fb7a5169fe59b90b5346767c216e95382e616b93fb5288535f2764801701
---

# ProjectBindDrawer

class in
UnityEditor.Connect

  

Implements interfaces:[IProjectEditorDrawer](Connect.IProjectEditorDrawer.md)

## Declaration

```csharp

```

### Description

A container that fetches the UIElements that draw the Project Binding UI, and subscribes to its events.

### Constructors

| Constructor | Description |
| --- | --- |
| [ProjectBindDrawer](Connect.ProjectBindDrawer-ctor.md) | The default constructor for the Drawer that subscribes to the callback events for the Link and Create buttons. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Connect.ProjectBindDrawer.Dispose.md) | Disposes of the UI. |
| [GetVisualElement](Connect.ProjectBindDrawer.GetVisualElement.md) | Retrieves the ProjectBind UI. |

### Events

| Event | Description |
| --- | --- |
| [exceptionCallback](Connect.ProjectBindDrawer-exceptionCallback.md) | An event that fires when an exception is thrown within the Project Bind UI. |
| [stateChangeButtonFired](Connect.ProjectBindDrawer-stateChangeButtonFired.md) | An event that fires when any button within the Project Bind UI causes a state change. |
