---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerEventBase_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerEventBase_1.html"
source_sha256: 019ec483271bed604624c2b0cb5de4f0b9da3a0a8410df1977d01e9bde79befe
---

# PointerEventBase<T0>

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.EventBase\_1](UIElements.EventBase_1.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[IPointerEvent](UIElements.IPointerEvent.md)

## Declaration

```csharp

```

### Description

Base class for all pointer-related events.

Pointer events are sent when a user interacts with the mouse, touchscreen, or digital pens.  
  
 By default, pointer events trickle down the hierarchy of visual elements and then bubble up
back to the root.  
  
 A cycle of pointer events occurs as follows:

- The user presses a mouse button, touches the screen, or otherwise causes a [PointerDownEvent](UIElements.PointerDownEvent.md) to be sent.
- If the user changes the pointer's state, a [PointerMoveEvent](UIElements.PointerMoveEvent.md) is sent. Multiple PointerMove events are sent if multiple properties of the pointer change.
- If the user cancels the loop, a [PointerCancelEvent](UIElements.PointerCancelEvent.md) is sent.
- If the user doesn't cancel the loop, and either releases the last button pressed or releases the last touch, a [PointerUpEvent](UIElements.PointerUpEvent.md) is sent.
- If the initial [PointerDownEvent](UIElements.PointerDownEvent.md) and the [PointerUpEvent](UIElements.PointerUpEvent.md) occur on the same visual element, a [ClickEvent](UIElements.ClickEvent.md) is sent.

Refer to the [Pointer events](../Manual/UIE-Pointer-Events.md) manual page for more information and examples.

### Properties

| Property | Description |
| --- | --- |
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

### Protected Methods

| Method | Description |
| --- | --- |
| [Init](UIElements.PointerEventBase_1.Init.md) | Resets the event members to their initial values. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetPooled](UIElements.PointerEventBase_1.GetPooled.md) | Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use Dispose() to release them. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [bubbles](UIElements.EventBase-bubbles.md) | Returns whether this event type bubbles up in the event propagation path during the BubbleUp phase. |
| [currentTarget](UIElements.EventBase-currentTarget.md) | The current target of the event. This is the VisualElement, in the propagation path, for which event handlers are currently being executed. |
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
