---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPanel-contextType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPanel-contextType.html"
source_sha256: 54b1f5ca18275690d628fd3599a526dc363836e3b6c39df0c9b8fe8d9a3123fd
---

# [IPanel](UIElements.IPanel.md).contextType

## Declaration

```csharp
public UIElements.ContextType contextType;
```

### Description

Describes in which context a VisualElement hierarchy is being run.

The context type of a Panel affects how it resolves certain styles and receives specific events.
For example, drag-and-drop and command events are only sent to Editor-type Panels.
  
  
Additional resources: [DragAndDropEventBase<T0>](UIElements.DragAndDropEventBase_1.md), [CommandEventBase<T0>](UIElements.CommandEventBase_1.md)
