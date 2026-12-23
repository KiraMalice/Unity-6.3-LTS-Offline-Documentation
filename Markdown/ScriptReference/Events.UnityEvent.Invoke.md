---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEvent.Invoke.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEvent.Invoke.html"
source_sha256: 0b6d655b6d3f440fa7ca30d5210d3c14537135ab3c9b82f9eee81d090b28e497
---

# [UnityEvent](Events.UnityEvent.md).Invoke

## Declaration

```csharp
public void Invoke();
```

### Description

Invoke all registered callbacks both runtime and persistent.

All registered callbacks will trigger when the event is invoked. A listener is invoked only once per event. The order of execution of the registered callbacks is not guaranteed.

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
            //Invoke the event, triggering all registered callbacks.
            m_MyEvent.Invoke();
        }
    }

    void OnEventTriggered()
    {
        Debug.Log("Callback executed");
    }
}
```
