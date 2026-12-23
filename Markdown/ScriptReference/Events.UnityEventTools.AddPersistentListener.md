---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.AddPersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.AddPersistentListener.html"
source_sha256: b783d7de15d657458780e8995bbdb398be769da669563414f8d076bf464ddbb4
---

# [UnityEventTools](Events.UnityEventTools.md).AddPersistentListener

## Declaration

```csharp
public static void AddPersistentListener(Events.UnityEventBase unityEvent);
```

## Declaration

```csharp
public static void AddPersistentListener(Events.UnityEvent unityEvent,
Events.UnityAction call);
```

## Declaration

```csharp
public static void AddPersistentListener(Events.UnityEvent_1 unityEvent,
Events.UnityAction_1 call);
```

## Declaration

```csharp
public static void AddPersistentListener(Events.UnityEvent_2 unityEvent,
Events.UnityAction_2 call);
```

## Declaration

```csharp
public static void AddPersistentListener(Events.UnityEvent_3 unityEvent,
Events.UnityAction_3 call);
```

## Declaration

```csharp
public static void AddPersistentListener(Events.UnityEvent_4 unityEvent,
Events.UnityAction_4 call);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| call | Function to call. |

### Description

Adds a persistent call to the listener. Will be invoked with the arguments as defined by the Event and sent from the call location.
