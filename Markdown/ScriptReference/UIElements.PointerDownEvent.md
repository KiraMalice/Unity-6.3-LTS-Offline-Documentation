---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerDownEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerDownEvent.html"
source_sha256: 8705ec24b20450430888c1777c4dc9e3634a5d4099fd821461107c026229bd71
---

# PointerDownEvent

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.PointerEventBase\_1](UIElements.PointerEventBase_1.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Sends when a pointer is pressed inside a visual element.

In a runtime UI, a `PointerDownEvent` is sent each time a user touches the screen or presses a mouse button.
  
  
In an Editor UI, a `PointerDownEvent` is sent when a user initially touches the screen or presses a mouse button. However,
If the user presses additional mouse buttons (right or middle) without releasing the initial one, the PointerMoveEvents is
sent not the `PointerDownEvent`. Releasing all mouse buttons and pressing a mouse button again sends a new `PointerDownEvent`.
  
  
A `PointerDownEvent` follows the default pointer [event propagation path](../Manual/UIE-Events-Dispatching.md). It trickles down, bubbles up,
and is cancellable.
  
  
Disabled elements don't receive this event.
  
  
For information about how the `PointerDownEvent` relates to other pointer events, refer to [PointerEventBase<T0>](UIElements.PointerEventBase_1.md)
and [Pointer events](../Manual/UIE-Pointer-Events.md).
  
  
Additional resources: [PointerMoveEvent](UIElements.PointerMoveEvent.md), [PointerUpEvent](UIElements.PointerUpEvent.md), [PointerCancelEvent](UIElements.PointerCancelEvent.md)

```csharp
 // This example creates a ClickDetector class to detect a click sequence.

 namespace UnityEngine.UIElements
 {
     public class ClickDetector : VisualElement
     {
         public ClickDetector()
         {
             RegisterCallback<PointerDownEvent>(ProcessEvent);
             RegisterCallback<PointerMoveEvent>(ProcessEvent);
             RegisterCallback<PointerUpEvent>(ProcessEvent);
         }
         private void ProcessEvent<TEvent>(PointerEventBase<TEvent> evt)
             where TEvent : PointerEventBase<TEvent>, new()
         {
             if (evt.eventTypeId == PointerDownEvent.TypeId() && evt.button == 0)
             {
                 StartClickTracking(evt);
             }
             else if (evt.eventTypeId == PointerMoveEvent.TypeId())
             {
                 // Button 1 was pressed while another button was already pressed.
                 if (evt.button == 0 && (evt.pressedButtons & 1) == 1)
                 {
                     StartClickTracking(evt);
                 }
                 // Button 1 is released while another button is still pressed.
                 else if (evt.button == 0 && (evt.pressedButtons & 1) == 0)
                 {
                     SendClickEvent(evt);
                 }
                 // Pointer movement detected or button state changed.
                 else
                 {
                     UpdateClickStatus(evt);
                 }
             }
             else if (evt.eventTypeId == PointerUpEvent.TypeId() && evt.button == 0)
             {
                 SendClickEvent(evt);
             }
         }

         private void StartClickTracking(IPointerEvent evt) { Debug.Log("Starting click sequence"); }
         private void UpdateClickStatus(IPointerEvent evt) { Debug.Log("Tracking"); }
         private void SendClickEvent(IPointerEvent evt) { Debug.Log("Completed click"); }
     }
 }
```

### Constructors

| Constructor | Description |
| --- | --- |
| [PointerDownEvent](UIElements.PointerDownEvent-ctor.md) | Constructor. Avoid creating new event instances. Instead, use GetPooled() to get an instance from a pool of reusable event instances. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Init](UIElements.PointerDownEvent.Init.md) | Resets the event members to their initial values. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [bubbles](UIElements.EventBase-bubbles.md) | Returns whether this event type bubbles up in the event propagation path during the BubbleUp phase. |
| [dispatch](UIElements.EventBase-dispatch.md) | Indicates whether the event is being dispatched to a visual element. An event cannot be redispatched while it being dispatched. If you need to recursively dispatch an event, it is recommended that you use a copy of the event. |
| [ignoreDisabledElements](UIElements.EventBase-ignoreDisabledElements.md) | If this property is true, callbacks for this event are not invoked when the current target is disabled, unless those callbacks are registered using the CallbackOptions.IncludeDisabled option. |
| [imguiEvent](UIElements.EventBase-imguiEvent.md) | The IMGUIEvent at the source of this event. The source can be null since not all events are generated by IMGUI. |
| [isImmediatePropagationStopped](UIElements.EventBase-isImmediatePropagationStopped.md) | Indicates whether StopImmediatePropagation was called for this event. |
| [isPropagationStopped](UIElements.EventBase-isPropagationStopped.md) | Returns true if StopPropagation or StopImmediatePropagation was called for this event. |
| [originalMousePosition](UIElements.EventBase-originalMousePosition.md) | The original mouse position of the IMGUI event, before it is transformed to the current target local coordinates. |
| [pooled](UIElements.EventBase-pooled.md) | Whether the event is allocated from a pool of events. |
| [propagationPhase](UIElements.EventBase-propagationPhase.md) | The current propagation phase for this event. |
| [target](UIElements.EventBase-target.md) | The target visual element that received this event. Unlike currentTarget, this target does not change when the event is sent to other elements along the propagation path. |
| [timestamp](UIElements.EventBase-timestamp.md) | The time when the event was dispatched, in milliseconds. |
| [tricklesDown](UIElements.EventBase-tricklesDown.md) | Returns whether this event is sent down the event propagation path during the TrickleDown phase. |
| [eventTypeId](UIElements.EventBase_1-eventTypeId.md) | See EventBase.eventTypeId. |
| [actionKey](UIElements.PointerEventBase_1-actionKey.md) | Gets a boolean value that indicates whether the platform-specific action key is pressed. |
| [altitudeAngle](UIElements.PointerEventBase_1-altitudeAngle.md) | Gets the angle of the stylus relative to the surface, in radians |
| [altKey](UIElements.PointerEventBase_1-altKey.md) | Gets a boolean value that indicates whether the Alt key is pressed. |
| [azimuthAngle](UIElements.PointerEventBase_1-azimuthAngle.md) | Gets the angle of the stylus relative to the x-axis, in radians. |
| [button](UIElements.PointerEventBase_1-button.md) | Gets a value that indicates which mouse button was pressed or released (if any) to cause this event: 0 is the left button, 1 is the right button, 2 is the middle button. A negative value indicates that no mouse button changed state during this event. |
| [clickCount](UIElements.PointerEventBase_1-clickCount.md) | Gets the number of consecutive times a down-up sequence was executed in a short amount of time with the same pointer ID and button. |
| [commandKey](UIElements.PointerEventBase_1-commandKey.md) | Gets a boolean value that indicates whether the Windows/Cmd key is pressed. |
| [ctrlKey](UIElements.PointerEventBase_1-ctrlKey.md) | Gets a boolean value that indicates whether the Ctrl key is pressed. |
| [currentTarget](UIElements.PointerEventBase_1-currentTarget.md) | Gets the current target of the event. |
| [deltaPosition](UIElements.PointerEventBase_1-deltaPosition.md) | Gets the difference between the pointer's position during the previous pointer event and its position during the current pointer event. |
| [deltaTime](UIElements.PointerEventBase_1-deltaTime.md) | Gets the amount of time that has elapsed since the last recorded change in pointer values, in seconds. |
| [isPrimary](UIElements.PointerEventBase_1-isPrimary.md) | Gets a boolean value that indicates whether the pointer is a primary pointer. True means the pointer is a primary pointer. False means it isn't. |
| [localPosition](UIElements.PointerEventBase_1-localPosition.md) | Gets the pointer position in the current target's coordinate system. |
| [modifiers](UIElements.PointerEventBase_1-modifiers.md) | Gets flags that indicate whether modifier keys (Alt, Ctrl, Shift, Windows/Cmd) are pressed. |
| [penStatus](UIElements.PointerEventBase_1-penStatus.md) | Specifies the state of the pen. For example, whether the pen is in contact with the screen or tablet, whether the pen is inverted, and whether buttons are pressed. On macOS, penStatus will not reflect changes to button mappings. |
| [pointerId](UIElements.PointerEventBase_1-pointerId.md) | Gets the identifier of the pointer that sent the event. |
| [pointerType](UIElements.PointerEventBase_1-pointerType.md) | Gets the type of pointer that created the event. |
| [position](UIElements.PointerEventBase_1-position.md) | Gets the pointer position in the panel coordinate system. |
| [pressedButtons](UIElements.PointerEventBase_1-pressedButtons.md) | Gets a bitmask that describes the buttons that are currently pressed. |
| [pressure](UIElements.PointerEventBase_1-pressure.md) | Gets the amount of pressure currently applied by a touch. |
| [radius](UIElements.PointerEventBase_1-radius.md) | Gets an estimate of the radius of a touch. |
| [radiusVariance](UIElements.PointerEventBase_1-radiusVariance.md) | Gets the accuracy of the touch radius. |
| [shiftKey](UIElements.PointerEventBase_1-shiftKey.md) | Gets a boolean value that indicates whether the Shift key is pressed. |
| [tangentialPressure](UIElements.PointerEventBase_1-tangentialPressure.md) | Gets the pressure applied to an additional pressure-sensitive control on the stylus. |
| [tilt](UIElements.PointerEventBase_1-tilt.md) | Specifies the angle of the pen relative to the X and Y axis respectively, in radians. |
| [twist](UIElements.PointerEventBase_1-twist.md) | Gets the rotation of the stylus around its axis, in radians. |

### Public Methods

| Method | Description |
| --- | --- |
| [StopImmediatePropagation](UIElements.EventBase.StopImmediatePropagation.md) | Stops the propagation of the event to other targets, and prevents other subscribers to the event on this target to receive the event. |
| [StopPropagation](UIElements.EventBase.StopPropagation.md) | Stops the propagation of the event to other targets. All subscribers to the event on this target still receive the event. |
| [Dispose](UIElements.EventBase_1.Dispose.md) | Implementation of IDispose. |

### Protected Methods

| Method | Description |
| --- | --- |
| [PostDispatch](UIElements.EventBase.PostDispatch.md) | Allows subclasses to perform custom logic after the event has been dispatched. |
| [PreDispatch](UIElements.EventBase.PreDispatch.md) | Allows subclasses to perform custom logic before the event is dispatched. |

### Static Methods

| Method | Description |
| --- | --- |
| [RegisterEventType](UIElements.EventBase.RegisterEventType.md) | Registers an event class to the event type system. |
| [GetPooled](UIElements.EventBase_1.GetPooled.md) | Gets an event from the event pool. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use Dispose() to release them. |
| [SetCreateFunction](UIElements.EventBase_1.SetCreateFunction.md) | Allows to provide a function to create the event instance without relying on Activator.CreateInstance. |
| [TypeId](UIElements.EventBase_1.TypeId.md) | Retrieves the type ID for this event instance. |
| [GetPooled](UIElements.PointerEventBase_1.GetPooled.md) | Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use Dispose() to release them. |
