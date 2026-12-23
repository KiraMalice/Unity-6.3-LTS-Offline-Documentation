---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEvent.html"
source_sha256: 9b081cb76528c2ad0ddbfe66d88ffb375ee4921c902686e145f63479a61613ec
---

# UnityEvent

class in
UnityEngine.Events

/

Inherits from:[Events.UnityEventBase](Events.UnityEventBase.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A zero-argument event callback that persists with the Scene and allows the registration of runtime and persistent listeners.

You can use this class to add runtime listeners or define persistent listeners in the Unity Editor. You can also use this class to manage callbacks for game events or UI interactions.
This is particularly useful for game components to communicate without tight coupling.
UnityEvent can also be awaited in any async method.

```csharp
using UnityEngine;
using UnityEngine.Events;

public class ExampleClass : MonoBehaviour
{
    UnityEvent m_MyEvent;

    void Start()
    {
        if (m_MyEvent == null)
            m_MyEvent = new UnityEvent();

        m_MyEvent.AddListener(OnEventTriggered);
    }

    void Update()
    {
        if (Input.anyKeyDown && m_MyEvent != null)
        {
            m_MyEvent.Invoke();
        }
    }

    void OnEventTriggered()
    {
        Debug.Log("Callback executed");
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [UnityEvent](Events.UnityEvent-ctor.md) | Initializes a new instance of the UnityEvent class. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddListener](Events.UnityEvent.AddListener.md) | Adds a runtime listener to the UnityEvent. |
| [Invoke](Events.UnityEvent.Invoke.md) | Invoke all registered callbacks both runtime and persistent. |
| [RemoveListener](Events.UnityEvent.RemoveListener.md) | Removes a runtime listener from the UnityEvent. |

### Inherited Members

### Public Methods

| Method | Description |
| --- | --- |
| [GetPersistentEventCount](Events.UnityEventBase.GetPersistentEventCount.md) | Get the number of registered persistent listeners. |
| [GetPersistentListenerState](Events.UnityEventBase.GetPersistentListenerState.md) | Returns the execution state of a persistent listener. |
| [GetPersistentMethodName](Events.UnityEventBase.GetPersistentMethodName.md) | Get the target method name of the listener at index index. |
| [GetPersistentTarget](Events.UnityEventBase.GetPersistentTarget.md) | Get the target component of the listener at index index. |
| [RemoveAllListeners](Events.UnityEventBase.RemoveAllListeners.md) | Remove all non-persistent (ie created from script) listeners from the event. |
| [SetPersistentListenerState](Events.UnityEventBase.SetPersistentListenerState.md) | Modify the execution state of a persistent listener. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetValidMethodInfo](Events.UnityEventBase.GetValidMethodInfo.md) | Given an object, function name, and a list of argument types; find the method that matches. |
