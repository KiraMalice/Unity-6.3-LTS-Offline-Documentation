---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.html"
source_sha256: 8708805ef68eec46365b251b9e216fef3e37d9d449144b7df01e6ce1e5c3014a
---

# CallbackEventHandler

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[IEventHandler](UIElements.IEventHandler.md)

## Declaration

```csharp

```

### Description

Interface for classes capable of having callbacks to handle events.

### Public Methods

| Method | Description |
| --- | --- |
| [HasBubbleUpHandlers](UIElements.CallbackEventHandler.HasBubbleUpHandlers.md) | Return true if event handlers for the event propagation BubbleUp phase have been attached to this object. |
| [HasTrickleDownHandlers](UIElements.CallbackEventHandler.HasTrickleDownHandlers.md) | Returns true if event handlers, for the event propagation TrickleDown phase, are attached to this object. |
| [RegisterCallback](UIElements.CallbackEventHandler.RegisterCallback.md) | Adds an event handler to the instance. |
| [RegisterCallbackOnce](UIElements.CallbackEventHandler.RegisterCallbackOnce.md) | Adds an event handler to the instance. The event handler is automatically unregistered after it has been invoked exactly once. |
| [SendEvent](UIElements.CallbackEventHandler.SendEvent.md) | Sends an event to the event handler. |
| [UnregisterAllRemovableCallbacks](UIElements.CallbackEventHandler.UnregisterAllRemovableCallbacks.md) | Removes all callbacks registered with CallbackOptions.Removable from the instance. |
| [UnregisterCallback](UIElements.CallbackEventHandler.UnregisterCallback.md) | Remove callback from the instance. |

### Protected Methods

| Method | Description |
| --- | --- |
| [HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md) | Executes logic on this element during the BubbleUp phase, immediately before this element's BubbleUp callbacks. Calling StopPropagation will prevent further invocations of this method along the propagation path. |
| [HandleEventTrickleDown](UIElements.CallbackEventHandler.HandleEventTrickleDown.md) | Executes logic on this element during the TrickleDown phase, immediately after this element's TrickleDown callbacks. Calling StopPropagation will prevent further invocations of this method along the propagation path. |
| [NotifyPropertyChanged](UIElements.CallbackEventHandler.NotifyPropertyChanged.md) | Informs the data binding system that a property of a control has changed. |
