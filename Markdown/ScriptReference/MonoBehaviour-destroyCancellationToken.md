---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour-destroyCancellationToken.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour-destroyCancellationToken.html"
source_sha256: 2d70307dc7c3384973e50827cf9ec944d5de4db3d5c0efd38a014aaf46aa9f93
---

# [MonoBehaviour](MonoBehaviour.md).destroyCancellationToken

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public CancellationToken destroyCancellationToken;
```

### Description

Cancellation token raised when the MonoBehaviour is destroyed (Read Only).

**Note:** You must cache the `destroyCancellationToken` before you destroy the MonoBehaviour object.
