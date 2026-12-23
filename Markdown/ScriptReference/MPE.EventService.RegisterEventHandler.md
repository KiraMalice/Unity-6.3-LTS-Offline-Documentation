---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.RegisterEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.RegisterEventHandler.html"
source_sha256: 6c6c0d3af4ffd2c05ff5eba0829b635e39ab03170765ba7a8523f9aa3da977d7
---

# [EventService](MPE.EventService.md).RegisterEventHandler

## Declaration

```csharp
public static Unity.Android.Gradle.Manifest.Action RegisterEventHandler(string eventType,
Action<string,object[]> handler);
```

## Declaration

```csharp
public static Unity.Android.Gradle.Manifest.Action RegisterEventHandler(string eventType,
Func<string,object[],object> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventType | The event type name. |
| handler | The handler. |

### Returns

**Action**
An action that, when invoked, unregisters the handler (see EventService.Off).

### Description

Registers a handler for a specific event type. The handler is called whenever a message of the specified type is sent. Messages are sent using [EventService.Emit](MPE.EventService.Emit.md) or [EventService.Request](MPE.EventService.Request.md).
