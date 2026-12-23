---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Connect.CoppaDrawer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Connect.CoppaDrawer.html"
source_sha256: b95c55704f666c936565a90dd6723e6114e9f668c44771ee6a595a589740cd9a
---

# CoppaDrawer

class in
UnityEditor.Connect

  

Implements interfaces:[IProjectEditorDrawer](Connect.IProjectEditorDrawer.md)

## Declaration

```csharp

```

### Description

A container that fetches the UIElements that draw the COPPA compliance UI and subscribes to its events.

### Constructors

| Constructor | Description |
| --- | --- |
| [CoppaDrawer](Connect.CoppaDrawer-ctor.md) | The default constructor for the COPPA UI drawer that subscribes to the callback events for the Cancel and Save buttons. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Connect.CoppaDrawer.Dispose.md) | Disposes of the UI. |
| [GetVisualElement](Connect.CoppaDrawer.GetVisualElement.md) | A method that retrieves the Coppa compliance UI. |

### Events

| Event | Description |
| --- | --- |
| [exceptionCallback](Connect.CoppaDrawer-exceptionCallback.md) | An event that fires when an exception is thrown within the COPPA Compliance UI. |
| [stateChangeButtonFired](Connect.CoppaDrawer-stateChangeButtonFired.md) | An event that fires when any button causes a state change within the COPPA compliance UI. |
