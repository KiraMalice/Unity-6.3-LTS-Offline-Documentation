---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEvent_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEvent_2.html"
source_sha256: 284f445724b6e11aca85d3c7712702a8251367a36b87b7cce9ed0c331aa79460
---

# UnityEvent<T0,T1>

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

Two argument version of [UnityEvent](Events.UnityEvent.md).

Generics are supported, specify type parameters on initialization as shown in the example. Refer to [Configure callbacks in the Inspector](../Manual/UnityEvents.md) for details on configuring callbacks in the Inspector window.

```csharp
using UnityEngine;
using UnityEngine.Events;

public class ExampleClass : MonoBehaviour
{
    UnityEvent<int, int> m_MyEvent;

    void Start()
    {
        if (m_MyEvent == null)
            m_MyEvent = new UnityEvent<int, int>();

        m_MyEvent.AddListener(DoSomething);
    }

    void Update()
    {
        if (Input.anyKeyDown && m_MyEvent != null)
        {
            m_MyEvent.Invoke(5, 6);
        }
    }

    void DoSomething(int i, int j)
    {
        Debug.Log("Callback called " + i + ", " + j);
    }
}
```

Note: UnityEvent can also be awaited in any async method.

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
