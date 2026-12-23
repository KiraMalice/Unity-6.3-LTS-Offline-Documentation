---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.TrySend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.TrySend.html"
source_sha256: 3418397977db700e19bb8db17115746544c23e598a1f101f95b6a1d1b56ea925
---

# [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).TrySend

## Declaration

```csharp
public bool TrySend(Guid messageId,
byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | The type ID of the message that is sent to the Editor. |

### Returns

**bool**
Returns true when the Player sends data successfully, and false when there is no space in the socket ring buffer or sending fails.

### Description

Attempt to sends data to the Editor.
