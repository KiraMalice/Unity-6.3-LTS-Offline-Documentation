---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.RegisterDisconnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.RegisterDisconnection.html"
source_sha256: 40c31fcf48755c813b43e1f3df53123744c60a39b2abafb7012878a8c830240e
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).RegisterDisconnection

## Declaration

```csharp
public void RegisterDisconnection(UnityAction<int> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The Action that is called when the Player with the given Player ID disconnects. |

### Description

Registers a callback on a Player when that Player disconnects.
