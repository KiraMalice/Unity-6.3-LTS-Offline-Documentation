---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Application.InvokeOnUIThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Application.InvokeOnUIThread.html"
source_sha256: e862bcf1907050257a8288af8fb52cfaa5986d29ec7cbef778435779907bf037
---

# [Application](WSA.Application.md).InvokeOnUIThread

## Declaration

```csharp
public static void InvokeOnUIThread(WSA.AppCallbackItem item,
bool waitUntilDone);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item to execute. |
| waitUntilDone | Wait until item is executed. |

### Description

Executes callback item on UI thread.

More information on UI and application threads can be found [here](../Manual/windowsstore-appcallbacks.md).
