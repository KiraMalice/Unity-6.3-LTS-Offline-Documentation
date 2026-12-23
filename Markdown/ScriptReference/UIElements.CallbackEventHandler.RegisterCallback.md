---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.RegisterCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.RegisterCallback.html"
source_sha256: 6afd34fbacc6b6f37dd1f896537e0d7f59476afae9c7da93f1855a200f7b2937
---

# [CallbackEventHandler](UIElements.CallbackEventHandler.md).RegisterCallback

## Declaration

```csharp
public void RegisterCallback(EventCallback<TEventType> callback,
UIElements.TrickleDown useTrickleDown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The event handler to add. If the handler is null, this method throws an exception. |
| useTrickleDown | By default, this callback is called during the BubbleUp phase. Pass `TrickleDown.TrickleDown` to call this callback during the TrickleDown phase. |

### Description

Adds an event handler to the instance.

If the event handler is already registered for the same phase (either TrickleDown or BubbleUp), this method has no effect.  
  
 Refer to the [Handle event callbacks and value changes](../Manual/UIE-Events-Handling.md) manual page for more information and examples.
  
  
Additional resources: [PropagationPhase](UIElements.PropagationPhase.md)

---

## Declaration

```csharp
public void RegisterCallback(EventCallback<TEventType,TUserArgsType> callback,
TUserArgsType userArgs,
UIElements.TrickleDown useTrickleDown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The event handler to add. If the handler is null, this method throws an exception. |
| userArgs | Data to pass to the callback. Use this argument to avoid closing on local variables. |
| useTrickleDown | By default, this callback is called during the BubbleUp phase. Pass `TrickleDown.TrickleDown` to call this callback during the TrickleDown phase. |

### Description

Adds an event handler to the instance.

If the event handler is already registered for the same phase (either TrickleDown or BubbleUp), this method has no effect.  
  
 Refer to the [Handle event callbacks and value changes](../Manual/UIE-Events-Handling.md) manual page for more information and examples.
  
  
Additional resources: [PropagationPhase](UIElements.PropagationPhase.md)

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class RegisterCallbackExample : MonoBehaviour
{
    void OnEnable()
    {
        var myClickableLabel = new Label("Click me");

        myClickableLabel.RegisterCallback<PointerDownEvent, string>((ev, userArg) =>
        {
            Debug.Log("Hello from " + userArg);
        }, gameObject.name);

        GetComponent<UIDocument>().rootVisualElement.Add(myClickableLabel);
    }
}
```

---

## Declaration

```csharp
public void RegisterCallback(EventCallback<TEventType> callback,
UIElements.CallbackOptions callbackOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The event handler to add. If the handler is null, this method throws an exception. |
| callbackOptions | Extra properties to set for the callback. |

### Description

Adds an event handler to the instance.

If the event handler is already registered for the same phase (either TrickleDown or BubbleUp), this method has no effect.  
  
 Refer to the [Handle event callbacks and value changes](../Manual/UIE-Events-Handling.md) manual page for more information and examples.
  
  
Additional resources: [PropagationPhase](UIElements.PropagationPhase.md)

---

## Declaration

```csharp
public void RegisterCallback(EventCallback<TEventType,TUserArgsType> callback,
TUserArgsType userArgs,
UIElements.CallbackOptions callbackOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The event handler to add. If the handler is null, this method throws an exception. |
| userArgs | Data to pass to the callback. Use this argument to avoid closing on local variables. |
| callbackOptions | Extra properties to set for the callback. |

### Description

Adds an event handler to the instance.

If the event handler is already registered for the same phase (either TrickleDown or BubbleUp), this method has no effect.  
  
 Refer to the [Handle event callbacks and value changes](../Manual/UIE-Events-Handling.md) manual page for more information and examples.
  
  
Additional resources: [PropagationPhase](UIElements.PropagationPhase.md)
