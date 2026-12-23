---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEvent-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEvent-ctor.html"
source_sha256: c16416997552fbb91d779b32c2cc95e372eb59ffaf2c2649883585298b4efb0f
---

# UnityEvent Constructor

## Declaration

```csharp
public UnityEvent();
```

### Description

Initializes a new instance of the UnityEvent class.

Use the constructor without arguments to create a zero-argument event callback. If your event requires arguments, use the generic versions of UnityEvent.

```csharp
using UnityEngine;
using UnityEngine.Events;

public class ExampleClass : MonoBehaviour
{
    UnityEvent m_ZeroArgEvent;
    UnityEvent<int> m_OneArgEvent;
    UnityEvent<int, int> m_TwoArgEvent;
    UnityEvent<int, int, int> m_ThreeArgEvent;
    UnityEvent<int, int, int, int> m_FourArgEvent;

    void Start()
    {
        //Construct simple UnityEvents from 0 up to 4 int arguments.
        if (m_ZeroArgEvent == null)
            m_ZeroArgEvent = new UnityEvent();

        if (m_OneArgEvent == null)
            m_OneArgEvent = new UnityEvent<int>();
            
        if (m_TwoArgEvent == null)
            m_TwoArgEvent = new UnityEvent<int, int>();

        if (m_ThreeArgEvent == null)
            m_ThreeArgEvent = new UnityEvent<int, int, int>();

        if (m_FourArgEvent == null)
            m_FourArgEvent = new UnityEvent<int, int, int, int>();
    }
}
```
