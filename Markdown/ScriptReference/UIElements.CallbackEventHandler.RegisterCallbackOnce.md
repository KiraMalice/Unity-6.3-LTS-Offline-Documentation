---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.RegisterCallbackOnce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.RegisterCallbackOnce.html"
source_sha256: b36e65d7f7e1ba323aa4af732452154d9e2905bd35105bda54cbbe8ca1004060
---

# [CallbackEventHandler](UIElements.CallbackEventHandler.md).RegisterCallbackOnce

## Declaration

```csharp
public void RegisterCallbackOnce(EventCallback<TEventType> callback,
UIElements.TrickleDown useTrickleDown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The event handler to add. If the handler is null, this method throws an exception. |
| useTrickleDown | By default, this callback is called during the BubbleUp phase. Pass `TrickleDown.TrickleDown` to call this callback during the TrickleDown phase. |

### Description

Adds an event handler to the instance.
The event handler is automatically unregistered after it has been invoked exactly once.

If the event handler is already registered for the same phase (either TrickleDown or BubbleUp)
and hasn't been invoked yet, this method has no effect.
  
  
Additional resources: [PropagationPhase](UIElements.PropagationPhase.md), [CallbackEventHandler.RegisterCallback](UIElements.CallbackEventHandler.RegisterCallback.md)

---

## Declaration

```csharp
public void RegisterCallbackOnce(EventCallback<TEventType,TUserArgsType> callback,
TUserArgsType userArgs,
UIElements.TrickleDown useTrickleDown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The event handler to add. If the handler is null, this method throws an exception. |
| userArgs | Data to pass to the callback. Use this argument to avoid closing on local variables. |
| useTrickleDown | By default, this callback is called during the BubbleUp phase. Pass TrickleDown.TrickleDown to call this callback during the TrickleDown phase. |

### Description

Adds an event handler to the instance.
The event handler is automatically unregistered after it has been invoked exactly once.

If the event handler is already registered for the same phase (either TrickleDown or BubbleUp)
and hasn't been invoked yet, this method has no effect.
  
  
Additional resources: [PropagationPhase](UIElements.PropagationPhase.md), [CallbackEventHandler.RegisterCallback](UIElements.CallbackEventHandler.RegisterCallback.md)
