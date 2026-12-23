---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Application.InvokeOnAppThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Application.InvokeOnAppThread.html"
source_sha256: da3350e73f6fc719607fb285fa3aa92ed0eb8c1eee0d6f8c5b718a120325a0d5
---

# [Application](WSA.Application.md).InvokeOnAppThread

## Declaration

```csharp
public static void InvokeOnAppThread(WSA.AppCallbackItem item,
bool waitUntilDone);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item to execute. |
| waitUntilDone | Wait until item is executed. |

### Description

Executes callback item on application thread.

More information on UI and application threads can be found [here](../Manual/windowsstore-appcallbacks.md).
