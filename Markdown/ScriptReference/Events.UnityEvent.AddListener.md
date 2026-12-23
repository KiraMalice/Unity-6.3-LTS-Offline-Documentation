---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEvent.AddListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEvent.AddListener.html"
source_sha256: f95a03b2f196993abda0dc2c52707fc0470fef3a8c670acdd36d376c30093bf0
---

# [UnityEvent](Events.UnityEvent.md).AddListener

## Declaration

```csharp
public void AddListener(Events.UnityAction call);
```

### Parameters

| Parameter | Description |
| --- | --- |
| call | The callback function to execute when the event is invoked. |

### Description

Adds a runtime listener to the UnityEvent.

This method registers a listener for the UnityEvent at runtime. If the same listener is added multiple times, it is invoked only once per event.

```csharp
//Attach this script to a GameObject
//This script creates a UnityEvent that calls a method when a key is pressed
//Note that 'q' exits this application.
using UnityEngine;
using UnityEngine.Events;

public class Example : MonoBehaviour
{
    UnityEvent m_MyEvent = new UnityEvent();

    void Start()
    {
        //Add a listener to the new Event. Calls OnKeyPressed method when invoked
        m_MyEvent.AddListener(OnKeyPressed);
    }

    void Update()
    {
        // Press Q to close the Listener
        if (Input.GetKeyDown("q") && m_MyEvent != null)
        {
            Debug.Log("Quitting");
            m_MyEvent.RemoveListener(OnKeyPressed);

            #if UNITY_EDITOR
            UnityEditor.EditorApplication.isPlaying = false;
            #endif

            Application.Quit();
        }

        //Press any other key to begin the action if the Event exists
        if (Input.anyKeyDown && m_MyEvent != null)
        {
            //Begin the action
            m_MyEvent.Invoke();
        }
    }

    void OnKeyPressed()
    {
        //Output message to the console
        Debug.Log("Q key pressed");
    }
}
```

Additional resources: [UnityEventTools.AddPersistentListener](Events.UnityEventTools.AddPersistentListener.md).
