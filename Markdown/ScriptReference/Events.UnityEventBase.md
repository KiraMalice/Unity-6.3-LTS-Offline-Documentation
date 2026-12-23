---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventBase.html"
source_sha256: e070bbf546ce617a1616595d377964ee91aaafe9fbd76925f45ac07bdf1e47ac
---

# UnityEventBase

class in
UnityEngine.Events

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

## Declaration

```csharp

```

### Description

Abstract base class for UnityEvents.

This class provides the base functionality for the UnityEvents.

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
