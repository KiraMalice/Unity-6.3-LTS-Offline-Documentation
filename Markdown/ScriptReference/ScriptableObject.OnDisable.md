---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableObject.OnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableObject.OnDisable.html"
source_sha256: 370379e3629ab0ba4f01c04732e7ed33df29372f4af454d75521c31bcd632aea
---

# [ScriptableObject](ScriptableObject.md).OnDisable()

[Switch to Manual](../Manual/class-ScriptableObject.md "Go to ScriptableObject Component in the Manual")

## Declaration

```csharp

```

### Description

This function is called when the scriptable object goes out of scope.

`OnDisable` is called in the following scenarios:

- On loading a scene in the [Hierarchy window](../Manual/Hierarchy.md), for any ScriptableObject that is currently loaded in memory but is not referenced in that scene.
- On invocation of [Resources.UnloadUnusedAssets](Resources.UnloadUnusedAssets.md) for any ScriptableObject that was previously deselected in the [Project window](../Manual/ProjectView.md).
- On [domain reload](../Manual/domain-reloading.md), for all ScriptableObjects loaded in memory. Subsequently `OnEnable` is called for these objects when they are recreated.

`OnDisable` cannot be a [coroutine](../Manual/Coroutines.md).

```csharp
using UnityEngine;
using System;

public class EventManager
{
    public static Action OnSomethingHappened;

    public static void TriggerEvent()
    {
        OnSomethingHappened?.Invoke();
    }
}

// ScriptableObject that listens to an event and unsubscribes when disabled
[CreateAssetMenu(menuName = "Example/Event Listener SO")]
public class EventListenerSO : ScriptableObject
{
    void OnEnable()
    {
        Debug.Log("ScriptableObject enabled. Subscribing to event.");
        EventManager.OnSomethingHappened += HandleEvent;
    }

    void OnDisable()
    {
        Debug.Log("ScriptableObject disabled. Unsubscribing from event.");
        EventManager.OnSomethingHappened -= HandleEvent;
    }

    void HandleEvent()
    {
        Debug.Log("Event received by ScriptableObject!");
    }
}
```
