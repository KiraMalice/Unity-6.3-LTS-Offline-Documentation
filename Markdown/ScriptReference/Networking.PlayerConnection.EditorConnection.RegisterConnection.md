---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.RegisterConnection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.RegisterConnection.html"
source_sha256: 02877e73b5a0f52a7f23e4b4e6fb5ebfea5d954c960df2315af9d5e8431cfb3d
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).RegisterConnection

## Declaration

```csharp
public void RegisterConnection(UnityAction<int> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | Action called when a new Player connects, with the Player ID of the Player. |

### Description

Registers a callback, executed when a new Player connects to the Editor.
