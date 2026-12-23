---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.SetUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.SetUserData.html"
source_sha256: 7e826ec6ef1f257a17c4db285c6514b6285fec2166a413f6fb60067b764fc699
---

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).SetUserData

## Declaration

```csharp
public static void SetUserData(U output,
Object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [PlayableOutput](Playables.PlayableOutput.md) used by this operation. |
| value | The new user data. |

### Description

Sets the opaque user data. This same data is passed as the last argument to ProcessFrame.
