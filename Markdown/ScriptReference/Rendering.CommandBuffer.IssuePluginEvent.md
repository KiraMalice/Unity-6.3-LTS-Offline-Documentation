---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginEvent.html"
source_sha256: 916b586ded6814afd4b3f80ae41c3478bb6baaac4fd397f6e1f48cf5399ffd8e
---

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginEvent

## Declaration

```csharp
public void IssuePluginEvent(IntPtr callback,
int eventID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Native code callback to queue for Unity's renderer to invoke. |
| eventID | User defined id to send to the callback. |

### Description

Send a user-defined event to a native code plugin.

See [GL.IssuePluginEvent](GL.IssuePluginEvent.md) for more details and an example.
