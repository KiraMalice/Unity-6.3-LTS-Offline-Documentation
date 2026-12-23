---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ChannelClient.NewRequestId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ChannelClient.NewRequestId.html"
source_sha256: 8ebdec420a09d6b0d54e005ea7d8e2cc8cefdaa2dae5c49c414e7055b539b80f
---

# [ChannelClient](MPE.ChannelClient.md).NewRequestId

## Declaration

```csharp
public int NewRequestId();
```

## Declaration

```csharp
public static int NewRequestId(int clientId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clientId | The ChannelClient ID to generate the request from. |

### Returns

**int**
The request ID.

### Description

Creates a unique request ID for this [ChannelClient](MPE.ChannelClient.md) in this instance of Unity. For more information about requests, see ChannelClient.Request.
