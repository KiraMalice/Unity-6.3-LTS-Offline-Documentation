---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-isModifiable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-isModifiable.html"
source_sha256: ca6c191b98090518bb45928b901d432704285fd067131e9a9f6fc548b290449a
---

# [UnityWebRequest](Networking.UnityWebRequest.md).isModifiable

## Declaration

```csharp
public bool isModifiable;
```

### Description

Returns `true` while a [UnityWebRequest](Networking.UnityWebRequest.md)’s configuration properties can be altered. (Read Only)

Examples of configuration properties include [downloadHandler](Networking.UnityWebRequest-downloadHandler.md), [method](Networking.UnityWebRequest-method.md) and [url](Networking.UnityWebRequest-url.md). This property will return `false` after a call to [Send](Networking.UnityWebRequest.Send.md).
