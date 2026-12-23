---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventTools.RemovePersistentListener.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventTools.RemovePersistentListener.html"
source_sha256: ad3ec3220e4af317f44057657132abcba4672aaaea25a507964f3e3fa87dd371
---

# [UnityEventTools](Events.UnityEventTools.md).RemovePersistentListener

## Declaration

```csharp
public static void RemovePersistentListener(Events.UnityEventBase unityEvent,
int index);
```

## Declaration

```csharp
public static void RemovePersistentListener(Events.UnityEventBase unityEvent,
Events.UnityAction call);
```

## Declaration

```csharp
public static void RemovePersistentListener(Events.UnityEventBase unityEvent,
Events.UnityAction_1 call);
```

## Declaration

```csharp
public static void RemovePersistentListener(Events.UnityEventBase unityEvent,
Events.UnityAction_2 call);
```

## Declaration

```csharp
public static void RemovePersistentListener(Events.UnityEventBase unityEvent,
Events.UnityAction_3 call);
```

## Declaration

```csharp
public static void RemovePersistentListener(Events.UnityEventBase unityEvent,
Events.UnityAction_4 call);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityEvent | Event to modify. |
| index | Index to remove (if specified). |
| call | Function to remove (if specified). |

### Description

Removes the given function from the event.

You can specify either the index of the listener function to remove, or the delegate type of the listener function to remove.
If you specify the delegate type, this method removes all occurrences of that listener function from the event. If you specify the the index, this method only removes the listener function at the index specified.
