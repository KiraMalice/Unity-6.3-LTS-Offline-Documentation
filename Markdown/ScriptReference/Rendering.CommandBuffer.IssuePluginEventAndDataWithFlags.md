---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginEventAndDataWithFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginEventAndDataWithFlags.html"
source_sha256: 7706f6fd78ededaead0273cdbb9099121e876afbf2259a937067d9efbccb0f93
---

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginEventAndDataWithFlags

## Declaration

```csharp
public void IssuePluginEventAndDataWithFlags(IntPtr callback,
int eventID,
Rendering.CustomMarkerCallbackFlags flags,
IntPtr data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Native code callback to queue for Unity's renderer to invoke. |
| eventID | Built in or user defined id to send to the callback. |
| flags | See [CustomMarkerCallbackFlags](Rendering.CustomMarkerCallbackFlags.md) for more details. |
| data | Custom data to pass to the native plugin callback. |

### Description

Send a user-defined event to a native code plugin with custom data and callback flags.
