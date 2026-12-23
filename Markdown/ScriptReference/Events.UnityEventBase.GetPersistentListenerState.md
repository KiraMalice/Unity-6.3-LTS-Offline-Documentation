---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventBase.GetPersistentListenerState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventBase.GetPersistentListenerState.html"
source_sha256: 59c662b012013823d2f65bd1ceb8f05c5a77cf97f2fe65f22d50a283903c4637
---

# [UnityEventBase](Events.UnityEventBase.md).GetPersistentListenerState

## Declaration

```csharp
public Events.UnityEventCallState GetPersistentListenerState(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the listener to query. |

### Returns

**UnityEventCallState**
Execution state of the persistent listener.

### Description

Returns the execution state of a persistent listener.

```csharp
using UnityEngine;
using UnityEngine.Events;

public class Example : MonoBehaviour
{
    public UnityEvent onAction;

    void Start()
    {
        // Prints out the details of all persistent events
        for (int i = 0; i < onAction.GetPersistentEventCount(); ++i)
        {
            var target = onAction.GetPersistentTarget(i);
            var method = onAction.GetPersistentMethodName(i);
            var state = onAction.GetPersistentListenerState(i);

            Debug.Log($"{target}:{method}({state})");
        }
    }
}
```
