---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.Unregister.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.Unregister.html"
source_sha256: 8fef9a9d219fc0718d1e8d7e7d5235c14ae7b969168d1b78b2b7cb98bf9d6b40
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).Unregister

## Declaration

```csharp
public void Unregister(Guid messageId,
UnityAction<MessageEventArgs> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| messageId | Message ID associated with the callback that you wish to deregister. |
| callback | The Action callback you wish to deregister. |

### Description

Deregisters a registered callback.

Only deregisters the callback that is matched with the given message ID and given Action.
