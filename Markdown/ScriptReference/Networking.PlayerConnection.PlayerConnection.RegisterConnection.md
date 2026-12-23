---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.PlayerConnection.RegisterConnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.PlayerConnection.RegisterConnection.html"
source_sha256: 232929470d57e2f70181f334a24a95c72f1b5b13705592e5fe7eee2227743ec5
---

# [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md).RegisterConnection

## Declaration

```csharp
public void RegisterConnection(UnityAction<int> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The action that is called when the Player connects to the Editor, with the Player ID of the Editor. |

### Description

Registers a callback that is invoked when the Editor connects to the Player.
