---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Focusable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Focusable.html"
source_sha256: 04aadf90a84069aab1333a0242470e16fea907155e6fbb1cb217f263bd2eb830
---

# Focusable

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.CallbackEventHandler](UIElements.CallbackEventHandler.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Base class for objects that can get the focus.

The focus is used to designate an element that will receive keyboard and navigation events.  
  
 You can retrieve a panel's current focused element using its FocusController's [FocusController.focusedElement](UIElements.FocusController-focusedElement.md) property.
  
  
Additional resources: [KeyboardEventBase<T0>](UIElements.KeyboardEventBase_1.md), [NavigationEventBase<T0>](UIElements.NavigationEventBase_1.md)

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class FocusExample : MonoBehaviour
{
    void OnEnable()
    {
        var startGameButton = GetComponent<UIDocument>().rootVisualElement.Q<Button>("StartGame");

        startGameButton.RegisterCallback<FocusInEvent>(ev =>
        {
            Debug.Log("FocusInEvent: button is focused and can be activated with keyboard or gamepad input.");
        });

        Debug.Log("Calling startGameButton.Focus().");
        startGameButton.Focus();

        var isFocused = startGameButton.focusController.focusedElement == startGameButton;
        Debug.Log("Immediately after startGameButton.Focus(): isFocused=" + isFocused);

        // Expected output:
        // > Calling startGameButton.Focus().
        // > FocusInEvent: button is focused and can be activated with keyboard or gamepad input.
        // > Immediately after startGameButton.Focus(): isFocused=true
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [canGrabFocus](UIElements.Focusable-canGrabFocus.md) | Whether the element can be focused. |
| [delegatesFocus](UIElements.Focusable-delegatesFocus.md) | Whether the element delegates the focus to its children. |
| [focusable](UIElements.Focusable-focusable.md) | Whether an element can potentially receive focus. |
| [focusController](UIElements.Focusable-focusController.md) | Returns the focus controller for this element. |
| [tabIndex](UIElements.Focusable-tabIndex.md) | An integer used to sort focusable elements in the focus ring. Must be greater than or equal to zero. |

### Public Methods

| Method | Description |
| --- | --- |
| [Blur](UIElements.Focusable.Blur.md) | Tell the element to release the focus. |
| [Focus](UIElements.Focusable.Focus.md) | Attempts to give the focus to this element. |

### Inherited Members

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
