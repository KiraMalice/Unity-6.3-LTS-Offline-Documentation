---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.INotifyValueChangedExtensions.RegisterValueChangedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.INotifyValueChangedExtensions.RegisterValueChangedCallback.html"
source_sha256: 2eae116305397f92b318fe784def830e6892ccc06a43c5570832d7da77aca820
---

# [INotifyValueChangedExtensions](UIElements.INotifyValueChangedExtensions.md).RegisterValueChangedCallback

## Declaration

```csharp
public static bool RegisterValueChangedCallback(INotifyValueChanged<T> control,
EventCallback<ChangeEvent<T>> callback);
```

### Description

Registers this callback to receive ChangeEvent\_1 when the value is changed.

This calls CallbackEventHandler.RegisterCallback\_1 on the same control (equivalent to registering a ChangeEvent\_1 callback directly). ChangeEvent\_1 participates in propagation; handlers on an ancestor receive bubbled events from descendant controls of the same event type.  
  
Use [EventBase.target](UIElements.EventBase-target.md) to identify which element originated the change, and [EventBase.currentTarget](UIElements.EventBase-currentTarget.md) for the element on which the callback was registered. Refer to the [Change events](../Manual/UIE-Change-Events.md) manual page for guidance on filtering and composite controls.
