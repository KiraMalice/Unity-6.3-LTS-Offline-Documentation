---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginEventAndData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginEventAndData.html"
source_sha256: d598e4e7672d8b2db522bd1b624d664374b9bf6b66426a81cb7cae982005fca5
---

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginEventAndData

## Declaration

```csharp
public void IssuePluginEventAndData(IntPtr callback,
int eventID,
IntPtr data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Native code callback to queue for Unity's renderer to invoke. |
| data | Custom data to pass to the native plugin callback. |
| eventID | Built in or user defined id to send to the callback. |

### Description

Send a user-defined event to a native code plugin with custom data.
