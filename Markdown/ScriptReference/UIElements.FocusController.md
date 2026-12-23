---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.FocusController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.FocusController.html"
source_sha256: 70ac8b41504a02d1ad37f137126cc042a9ce15fe25b915e7f995505e8121f87f
---

# FocusController

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Class in charge of managing the focus inside a Panel.

Each Panel should have an instance of this class. The instance holds the currently focused VisualElement and is responsible for changing it.
  
  
Additional resources: [IPanel](UIElements.IPanel.md)

### Properties

| Property | Description |
| --- | --- |
| [focusedElement](UIElements.FocusController-focusedElement.md) | The currently focused VisualElement. |

### Constructors

| Constructor | Description |
| --- | --- |
| [FocusController](UIElements.FocusController-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [IgnoreEvent](UIElements.FocusController.IgnoreEvent.md) | Instructs the FocusController to ignore the given event. This will prevent the event from changing the current focused VisualElement or triggering focus events. |
