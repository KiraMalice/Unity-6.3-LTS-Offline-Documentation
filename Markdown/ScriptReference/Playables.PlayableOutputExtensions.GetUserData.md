---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.GetUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.GetUserData.html"
source_sha256: 5eb2845d3782a147d387afba51f96fecf4fdab8fbdeffcf26a4564ac21a48766
---

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).GetUserData

## Declaration

```csharp
public static Object GetUserData(U output);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [PlayableOutput](Playables.PlayableOutput.md) used by this operation. |

### Returns

**Object**
The user data.

### Description

Returns the opaque user data. This is the same value as the last last argument of ProcessFrame.
