---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.PlayerConnection.EditorConnection.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.PlayerConnection.EditorConnection.Initialize.html"
source_sha256: 07d0348e2eeec18528be57fabee39da0c984e2d74409ae5f63f746a2818c7cf4
---

# [EditorConnection](Networking.PlayerConnection.EditorConnection.md).Initialize

## Declaration

```csharp
public void Initialize();
```

### Description

Initializes the EditorConnection.

Starts listening for Players.
If all the Players disconnect, the socket gets cleaned up, so you need to reinitialize the socket if you expect more connections.
