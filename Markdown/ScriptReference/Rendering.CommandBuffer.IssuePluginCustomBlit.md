---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.IssuePluginCustomBlit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.IssuePluginCustomBlit.html"
source_sha256: 6cc59adba19c8ab5044f7537e094ae199599b1212d1903da54ff96f3c7a7593b
---

# [CommandBuffer](Rendering.CommandBuffer.md).IssuePluginCustomBlit

## Declaration

```csharp
public void IssuePluginCustomBlit(IntPtr callback,
uint command,
Rendering.RenderTargetIdentifier source,
Rendering.RenderTargetIdentifier dest,
uint commandParam,
uint commandFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Native code callback to queue for Unity's renderer to invoke. |
| command | User defined command id to send to the callback. |
| source | Source render target. |
| dest | Destination render target. |
| commandParam | User data command parameters. |
| commandFlags | User data command flags. |

### Description

Send a user-defined blit event to a native code plugin.
